"""Check chunking without creating an AWS client or calling an embedding API."""
import unittest
from rag_engine import RAGEngine


class ChunkTests(unittest.TestCase):
    def setUp(self):
        self.engine = RAGEngine.__new__(RAGEngine)
        self.engine.tokenizer = None

    def test_empty_input_has_no_chunks(self):
        self.assertEqual(self.engine.chunk_text("   "), [])

    def test_sentence_boundaries(self):
        parts = self.engine._split_into_sentences("First.  Second?\nThird!")
        self.assertEqual(parts, ["First.", "Second?", "Third!"])

    def test_overlap_preserves_context_across_chunks(self):
        first, second = "A" * 3199 + ".", "B" * 2399 + "."
        chunks = self.engine.chunk_text(first + " " + second, overlap=100)
        self.assertEqual([c["chunk_index"] for c in chunks], [0, 1])
        self.assertEqual(chunks[0]["content"], first)
        self.assertEqual(chunks[1]["content"], first[-400:] + " " + second)
