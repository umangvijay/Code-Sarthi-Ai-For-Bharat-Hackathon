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

    def test_short_document_is_not_lost(self):
        self.assertEqual(self.engine.chunk_text("A small note.")[0]["content"], "A small note.")

    def test_zero_overlap_and_short_tail(self):
        first = "a" * 3199 + "."
        chunks = self.engine.chunk_text(first + " Last fact.", overlap=0)
        self.assertEqual([c["content"] for c in chunks], [first, "Last fact."])

    def test_overlap_alone_is_not_an_extra_chunk(self):
        self.assertEqual(len(self.engine.chunk_text("a" * 3200, overlap=600)), 1)

    def test_invalid_budget_rejected(self):
        for overlap in (-1, 800):
            with self.assertRaises(ValueError):
                self.engine.chunk_text("x", overlap=overlap)
