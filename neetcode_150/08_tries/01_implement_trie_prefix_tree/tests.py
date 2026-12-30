import sys
import unittest
from importlib import import_module
from pathlib import Path
from string import ascii_lowercase


PROBLEM_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = PROBLEM_DIR.parents[2]
PROBLEM_PACKAGE = ".".join(PROBLEM_DIR.relative_to(PROJECT_ROOT).parts)

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from utils.load_test_cases import load_test_cases


class TestImplementTrie(unittest.TestCase):
    cases = load_test_cases(PROBLEM_DIR / "test_cases.json")

    def _check_cases(self, trie_class) -> None:
        for case in self.cases:
            with self.subTest(name=case["name"]):
                # Calls share a trie within a case, but each case starts empty.
                trie = trie_class()
                methods = {
                    "insert": trie.insert,
                    "search": trie.search,
                    "startsWith": trie.startsWith,
                }
                self.assertEqual(len(case["input"]), len(case["expected"]))
                for index, (method, text) in enumerate(case["input"]):
                    self.assertIs(
                        methods[method](text),
                        case["expected"][index],
                        f"Step {index + 1}: {method}({text!r})",
                    )

        with self.subTest(name="maximum_length_word"):
            trie = trie_class()
            word = "ab" * 500
            self.assertIsNone(trie.insert(word))
            self.assertIs(trie.search(word), True)
            self.assertIs(trie.startsWith(word), True)
            self.assertIs(trie.search(word[:-1]), False)
            self.assertIs(trie.startsWith(word[:-1]), True)
            self.assertIs(trie.startsWith(word[:-1] + "z"), False)

        with self.subTest(name="all_letters_after_shared_prefix"):
            trie = trie_class()
            prefix = "a" * 999
            for letter in ascii_lowercase:
                self.assertIsNone(trie.insert(prefix + letter))
            self.assertIs(trie.startsWith(prefix), True)
            self.assertIs(trie.search(prefix), False)
            self.assertIsNone(trie.insert(prefix))
            self.assertIs(trie.search(prefix), True)
            for letter in ascii_lowercase:
                self.assertIs(trie.search(prefix + letter), True, f"Missing branch {letter!r}")

        with self.subTest(name="independent_instances"):
            first = trie_class()
            second = trie_class()
            first.insert("car")
            self.assertIs(second.startsWith("ca"), False)
            second.insert("cart")
            self.assertIs(second.search("car"), False)
            self.assertIs(first.startsWith("cart"), False)
            self.assertIs(first.search("car"), True)
            self.assertIs(second.search("cart"), True)

    def test_trie_node_implementation(self) -> None:
        module = import_module(
            ".a_trie_node_implementation.trie_node_implementation_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.TrieNodeImplementationSolution)

    def test_nested_dictionary_implementation(self) -> None:
        module = import_module(
            ".b_nested_dictionary_implementation.nested_dictionaries_solution", PROBLEM_PACKAGE
        )
        self._check_cases(module.NestedDictionariesSolution)


if __name__ == "__main__":
    unittest.main(verbosity=2)
