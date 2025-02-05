from pytest_bdd import types, parser

# types.FEATURE = "feature"
# types.SCENARIO_OUTLINE = "scenario outline"
# types.EXAMPLES = "examples"
# types.EXAMPLES_HEADERS = "example headers"
# types.EXAMPLE_LINE = "example line"
types.SCENARIO = "Cenário"
# types.BACKGROUND = "background"
types.GIVEN = "given"
types.WHEN = "when"
types.THEN = "then"
# types.TAG = "tag"

parser.STEP_PREFIXES = [
    ("Feature: ", types.FEATURE),
    ("Scenario Outline: ", types.SCENARIO_OUTLINE),
    ("Examples:", types.EXAMPLES),
    ("Cenário: ", types.SCENARIO),
    ("Background:", types.BACKGROUND),
    ("Dado que ", types.GIVEN),
    ("Quando ", types.WHEN),
    ("Então ", types.THEN),
    ("@", types.TAG),
    # Continuation of the previously mentioned step type
    ("E ", types.WHEN),
    ("Ou ", types.WHEN),
    ("Mas ", None),
]
