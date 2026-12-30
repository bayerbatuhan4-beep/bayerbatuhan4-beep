import unittest
from types import SimpleNamespace
from unittest.mock import Mock
from engine import generate

class EngineTest(unittest.TestCase):
    def test_response_and_metrics(self):
        completion = SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content=" Test response "))],
            usage=SimpleNamespace(prompt_tokens=3, completion_tokens=2),
        )
        factory = Mock()
        factory.return_value.chat.completions.create.return_value = completion
        answer, metrics = generate(" Explain ML ", 0.2, client_factory=factory)
        self.assertEqual(answer, "Test response")
        self.assertEqual(metrics["input_tokens"], 3)
        self.assertEqual(metrics["output_tokens"], 2)
        args = factory.return_value.chat.completions.create.call_args.kwargs
        self.assertEqual(args["messages"], [{"role": "user", "content": "Explain ML"}])
        self.assertEqual(args["max_tokens"], 200)
        self.assertEqual(args["temperature"], 0.2)

    def test_invalid_input(self):
        factory = Mock()
        for prompt, temp in [("", 0), ("  ", 0), ("x" * 2001, 0), ("valid", -1),
                             ("valid", 1.1), ("valid", float("nan")), ("valid", "bad")]:
            with self.subTest(prompt=prompt[:10], temp=temp):
                with self.assertRaises(ValueError):
                    generate(prompt, temp, client_factory=factory)
        factory.assert_not_called()

if __name__ == "__main__":
    unittest.main()
