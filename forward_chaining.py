# forward_chaining.py
rules = [
    ("체모가 있다", "포유류이다"),
    ("젖을 먹인다", "포유류이다"),
    ("포유류이다", "육식동물이다"),
    ("육식동물이다", "개이다")
]

facts = {"체모가 있다", "젖을 먹인다"}

def forward_chaining(rules, facts):
    inferred = set()
    while True:
        added = False
        for premise, conclusion in rules:
            if premise in facts and conclusion not in facts:
                facts.add(conclusion)
                inferred.add(conclusion)
                print(f"규칙 적용: {premise} → {conclusion}")
                added = True
        if not added:
            break
    return facts

final_facts = forward_chaining(rules, facts)
print("\n최종 추론 결과:", final_facts)
