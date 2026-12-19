"""Finite named-sentence lab; Python 3.9+, standard library only."""
import argparse
from itertools import combinations, product
import json
from pathlib import Path
import re
import sys


class LabError(ValueError):
    pass


POLICIES = ('context', 'support', 'prune', 'local', 'block')
PRED = {'IS_TRUE': 'T', 'IS_FALSE': 'F', 'IS_NULL': 'N', 'IS_PARADOX': 'P'}
RESERVED = set(PRED) | {'TRUE', 'FALSE', 'NULL', 'NOT', 'AND', 'OR'}
NAME = re.compile(r'[A-Za-z_][A-Za-z_0-9]*')


# Expressions are booleans, (predicate, name), or (operator, subexpression, ...).
# NULL is a declaration of absent reference, never an implicit missing name.
def parse_expr(text):
    tokens = re.findall(r'[A-Za-z_][A-Za-z_0-9]*|\S', text)
    if len(tokens) > 120:
        raise LabError('单句最多 120 个词法单元')
    pos = 0

    def take():
        nonlocal pos
        if pos == len(tokens):
            raise LabError('表达式意外结束')
        pos += 1
        return tokens[pos - 1]

    def expect(token):
        if take() != token:
            raise LabError('需要 ' + token)

    def expr(min_prec=0):
        token = take()
        if token in ('TRUE', 'FALSE'):
            left = token == 'TRUE'
        elif token in PRED:
            expect('(')
            name = take()
            if not NAME.fullmatch(name) or name in RESERVED:
                raise LabError('属性检查需要一个句名')
            expect(')')
            left = (token, name)
        elif token == '(':
            left = expr()
            expect(')')
        elif token == 'NOT':
            left = ('NOT', expr(3))
        else:
            raise LabError('无法解析 ' + repr(token) + '，引用请使用属性检查')
        while pos < len(tokens):
            prec = {'OR': 1, 'AND': 2}.get(tokens[pos], -1)
            if prec < min_prec:
                break
            left = (take(), left, expr(prec + 1))
        return left

    tree = expr()
    if pos != len(tokens):
        raise LabError('多余的符号 ' + repr(tokens[pos]))
    return tree


def refs(tree):
    if tree is None or isinstance(tree, bool):
        return set()
    if tree[0] in PRED:
        return {tree[1]}
    return set().union(*(refs(child) for child in tree[1:]))


def parse(source):
    program = {}
    for line_no, raw in enumerate(source.splitlines(), 1):
        line = raw.split('#', 1)[0].strip()
        if not line:
            continue
        name, sep, text = (part.strip() for part in line.partition(':='))
        if not sep or not NAME.fullmatch(name) or name in RESERVED or name in program:
            raise LabError(f'第 {line_no} 行：定义格式、名称或重复定义有误：{name}')
        try:
            program[name] = None if text == 'NULL' else parse_expr(text)
        except LabError as err:
            raise LabError(f'第 {line_no} 行：{err}') from err
    if not 1 <= len(program) <= 48:
        raise LabError('每次实验需要 1–48 张句卡')
    for name, tree in program.items():
        missing = refs(tree) - program.keys()
        if missing:
            raise LabError(f'{name} 引用了未定义的句卡 {sorted(missing)}；若要表示「无」，请显式声明为 NULL')
    return program


def fold(tree, env):
    """Substitute assigned observations, then apply only constant Boolean rules."""
    if isinstance(tree, bool):
        return tree
    op, arg = tree[:2]
    if op in PRED:
        return env[arg] == PRED[op] if arg in env else tree
    a = fold(arg, env)
    if op == 'NOT':
        return not a if isinstance(a, bool) else ('NOT', a)
    b = fold(tree[2], env)
    absorbing = op == 'OR'
    if a is absorbing or b is absorbing:
        return absorbing
    if isinstance(a, bool):
        return b
    if isinstance(b, bool):
        return a
    return op, a, b


def sink(graph):
    """Smallest forward closure is a sink SCC; ties by lexicographic order."""
    def closure(name):
        seen, todo = set(), [name]
        while todo:
            node = todo.pop()
            if node not in seen:
                seen.add(node)
                todo.extend(graph[node] - seen)
        return tuple(sorted(seen))
    return min(map(closure, graph), key=lambda c: (len(c), c))


def essential(tree, tick):
    """Remove arguments with no effect over T,F,P (NULL inputs already fixed)."""
    names = sorted(refs(tree))
    support = set()
    if not names:
        return tree
    # For each coordinate, compare outputs holding all others fixed.
    for name in names:
        other = [x for x in names if x != name]
        for values in product('TFP', repeat=len(other)):
            point = dict(zip(other, values))
            outcomes = set()
            for label in 'TFP':
                tick()
                point[name] = label
                outcomes.add(fold(tree, point))
            if len(outcomes) > 1:
                support.add(name)
                break
    # Any fixed value of an inessential argument produces the same function.
    return fold(tree, dict.fromkeys(set(names) - support, 'T'))


def contextual(tree, trial, group):
    """Inside one syntactic SCC, P is opaque. Outside it, read labels normally."""
    if isinstance(tree, bool):
        return 'T' if tree else 'F'
    op, arg = tree[:2]
    if op in PRED:
        if arg in group and trial[arg] == 'P':
            return 'P'
        return 'T' if trial[arg] == PRED[op] else 'F'
    a = contextual(arg, trial, group)
    if op == 'NOT':
        return {'T': 'F', 'F': 'T', 'P': 'P'}[a]
    b = contextual(tree[2], trial, group)
    decisive = 'T' if op == 'OR' else 'F'
    if decisive in (a, b):
        return decisive
    return 'P' if 'P' in (a, b) else a


def solve(program, policy='support', budget=100000, limit=500):
    """Branch on tied local optima. Only context checks even the P equations."""
    if policy not in POLICIES:
        raise LabError('未知策略')
    tried = 0
    models = []

    def tick():
        nonlocal tried
        tried += 1
        if tried > budget:
            raise LabError(f'超过 {budget} 次检查，结果未穷尽；请缩小输入或提高 --budget')

    def walk(env, steps):
        if len(env) == len(program):
            if len(models) >= limit:
                raise LabError(f'超过 {limit} 个模型，结果未穷尽；请缩小输入或提高 --limit')
            models.append({'values': {k: env[k] for k in sorted(env)}, 'steps': steps})
            return
        pending = {k: e for k, e in program.items() if k not in env}
        if policy in ('prune', 'support'):
            pending = {k: fold(e, env) for k, e in pending.items()}
        if policy == 'support':
            pending = {k: essential(e, tick) for k, e in pending.items()}
        graph = {k: refs(e) - env.keys() for k, e in pending.items()}
        group = sink(graph)
        sizes = [0, len(group)] if policy == 'block' else range(len(group) + 1)
        for count in sizes:
            found = False
            for marked in combinations(group, count):
                active = [k for k in group if k not in marked]
                for bits in product('TF', repeat=len(active)):
                    tick()
                    trial = {**env, **dict.fromkeys(marked, 'P'), **dict(zip(active, bits))}
                    if policy == 'context':
                        valid = all(contextual(pending[k], trial, group) == trial[k] for k in group)
                    else:
                        valid = all(fold(pending[k], trial) is (trial[k] == 'T') for k in active)
                    if valid:
                        found = True
                        step = {'group': list(group), 'suspended': [] if policy == 'context' else list(marked)}
                        walk(trial, steps + [step])
            if found:
                return
    walk({k: 'N' for k, e in program.items() if e is None}, [])
    return {'policy': policy, 'checked': tried, 'models': models}


def main():
    ap = argparse.ArgumentParser(description='四属性句卡实验室：枚举候选模型，不把多解视为无或悖')
    ap.add_argument('file', help='UTF-8 .logic 文件，或 - 从标准输入读取')
    ap.add_argument('--policy', choices=POLICIES + ('all',), default='support')
    ap.add_argument('--budget', type=int, default=100000, help='每个策略的检查上限（含依赖探测）')
    ap.add_argument('--limit', type=int, default=500, help='每个策略的模型数上限')
    ap.add_argument('--explain', action='store_true', help='列出求解顺序和被暂停的方程')
    ap.add_argument('--json', action='store_true', help='输出含步骤的 JSON 数组')
    args = ap.parse_args()
    try:
        source = sys.stdin.read() if args.file == '-' else Path(args.file).read_text(encoding='utf-8')
        program = parse(source)
        policies = POLICIES if args.policy == 'all' else [args.policy]
        results = [solve(program, p, args.budget, args.limit) for p in policies]
    except (OSError, ValueError) as err:
        ap.error(str(err))
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return
    for result in results:
        print(f"{result['policy']}：{len(result['models'])} 个候选模型，检查 {result['checked']} 次")
        for i, model in enumerate(result['models'], 1):
            print(f"  {i}. " + '  '.join(f'{k}={v}' for k, v in model['values'].items()))
            if args.explain:
                for step in model['steps']:
                    print('     求解', ','.join(step['group']), '；暂停方程：', ','.join(step['suspended']) or '无')


if __name__ == '__main__':
    main()
