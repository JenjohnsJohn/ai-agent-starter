def run(plan, catalog, budget):
    if type(budget) is not int or not 1 <= budget <= 20:
        raise ValueError("expected 1 to 20 steps")
    trace = []
    actions = iter(plan)
    for _ in range(budget):
        action = next(actions, None)
        if action == "finish":
            return "complete", trace
        if not isinstance(action, str) or action not in catalog:
            return "blocked", trace
        trace.append((action, catalog[action]))
    return "budget", trace
