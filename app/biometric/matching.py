from .aratek_wrapper import scanner

def verify_template(template1: bytes, template2: bytes) -> float:
    # Use scanner.match_templates
    score = scanner.match_templates(template1, template2)
    return score
