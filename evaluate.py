import json
import time
from rag_chat import generate_answer, retrieve
from sentence_transformers import SentenceTransformer
import numpy as np

# Load evaluation data
with open("eval_data.json") as f:
    eval_data = json.load(f)

# Load products for checking
with open("data/products.json") as f:
    products = json.load(f)

# Load embedding model for semantic similarity
embed_model = SentenceTransformer("all-MiniLM-L6-v2")

class RAGEvaluator:
    def __init__(self):
        self.results = []
        self.metrics = {
            "retrieval_precision": [],
            "retrieval_recall": [],
            "keyword_match": [],
            "semantic_similarity": [],
            "response_length": [],
            "latency": []
        }

    def evaluate_retrieval(self, question, expected_products, retrieved_sources):
        """Evaluate if the right products were retrieved"""
        if len(expected_products) == 0:
            return 1.0, 1.0  # For non-product questions (policy, etc.)

        retrieved_names = []
        for source in retrieved_sources:
            # Extract product names from source strings
            for prod in products:
                if prod["name"] in source:
                    retrieved_names.append(prod["name"])
                    break

        # Calculate precision and recall
        true_positives = len(set(expected_products) & set(retrieved_names))

        precision = true_positives / len(retrieved_names) if len(retrieved_names) > 0 else 0
        recall = true_positives / len(expected_products) if len(expected_products) > 0 else 0

        return precision, recall

    def evaluate_keywords(self, answer, expected_keywords):
        """Check if expected keywords are in the answer"""
        answer_lower = answer.lower()
        matched_keywords = sum(1 for kw in expected_keywords if kw.lower() in answer_lower)
        keyword_score = matched_keywords / len(expected_keywords) if len(expected_keywords) > 0 else 0
        return keyword_score

    def evaluate_semantic_similarity(self, answer, expected_keywords):
        """Measure semantic similarity between answer and expected keywords"""
        if len(expected_keywords) == 0:
            return 1.0

        # Embed the answer and expected keywords
        answer_embedding = embed_model.encode([answer])
        keyword_text = " ".join(expected_keywords)
        keyword_embedding = embed_model.encode([keyword_text])

        # Calculate cosine similarity
        similarity = np.dot(answer_embedding[0], keyword_embedding[0]) / (
            np.linalg.norm(answer_embedding[0]) * np.linalg.norm(keyword_embedding[0])
        )

        return float(similarity)

    def evaluate_response_quality(self, answer):
        """Check basic response quality metrics"""
        metrics = {
            "length": len(answer.split()),
            "has_price": "$" in answer,
            "has_question": "?" in answer,  # Should be False (no questions)
            "starts_with_filler": answer.lower().startswith(("based on", "our collection", "we have", "i recommend"))
        }
        return metrics

    def run_evaluation(self):
        """Run evaluation on all test cases"""
        print("=" * 80)
        print("RAG SHOPPING AGENT EVALUATION")
        print("=" * 80)
        print()

        for i, test_case in enumerate(eval_data):
            print(f"Test {i+1}/{len(eval_data)}: {test_case['question']}")

            # Measure latency
            start_time = time.time()
            result = generate_answer(test_case["question"])
            latency = time.time() - start_time

            answer = result["answer"]
            sources = result["sources"]

            # Evaluate retrieval
            precision, recall = self.evaluate_retrieval(
                test_case["question"],
                test_case["expected_products"],
                sources
            )

            # Evaluate keywords
            keyword_score = self.evaluate_keywords(answer, test_case["expected_keywords"])

            # Evaluate semantic similarity
            semantic_score = self.evaluate_semantic_similarity(answer, test_case["expected_keywords"])

            # Evaluate response quality
            quality = self.evaluate_response_quality(answer)

            # Store results
            test_result = {
                "question": test_case["question"],
                "category": test_case["category"],
                "answer": answer,
                "expected_products": test_case["expected_products"],
                "retrieved_sources": sources,
                "metrics": {
                    "retrieval_precision": precision,
                    "retrieval_recall": recall,
                    "keyword_match": keyword_score,
                    "semantic_similarity": semantic_score,
                    "latency_seconds": latency,
                    "response_length": quality["length"],
                    "has_unwanted_question": quality["has_question"]
                }
            }

            self.results.append(test_result)

            # Update aggregate metrics
            self.metrics["retrieval_precision"].append(precision)
            self.metrics["retrieval_recall"].append(recall)
            self.metrics["keyword_match"].append(keyword_score)
            self.metrics["semantic_similarity"].append(semantic_score)
            self.metrics["response_length"].append(quality["length"])
            self.metrics["latency"].append(latency)

            # Print summary
            print(f"  ✓ Precision: {precision:.2f} | Recall: {recall:.2f} | Keywords: {keyword_score:.2f} | Semantic: {semantic_score:.2f}")
            print(f"  ⏱ Latency: {latency:.2f}s | Length: {quality['length']} words")
            print()

        self.print_summary()
        self.save_results()

    def print_summary(self):
        """Print aggregate metrics"""
        print("=" * 80)
        print("EVALUATION SUMMARY")
        print("=" * 80)
        print()

        print(f"Total Test Cases: {len(self.results)}")
        print()

        print("RETRIEVAL METRICS:")
        print(f"  Average Precision: {np.mean(self.metrics['retrieval_precision']):.3f} (±{np.std(self.metrics['retrieval_precision']):.3f})")
        print(f"  Average Recall:    {np.mean(self.metrics['retrieval_recall']):.3f} (±{np.std(self.metrics['retrieval_recall']):.3f})")

        # F1 Score
        precision_avg = np.mean(self.metrics['retrieval_precision'])
        recall_avg = np.mean(self.metrics['retrieval_recall'])
        f1 = 2 * (precision_avg * recall_avg) / (precision_avg + recall_avg) if (precision_avg + recall_avg) > 0 else 0
        print(f"  F1 Score:          {f1:.3f}")
        print()

        print("ANSWER QUALITY METRICS:")
        print(f"  Keyword Match:     {np.mean(self.metrics['keyword_match']):.3f} (±{np.std(self.metrics['keyword_match']):.3f})")
        print(f"  Semantic Score:    {np.mean(self.metrics['semantic_similarity']):.3f} (±{np.std(self.metrics['semantic_similarity']):.3f})")
        print()

        print("PERFORMANCE METRICS:")
        print(f"  Avg Response Time: {np.mean(self.metrics['latency']):.2f}s (±{np.std(self.metrics['latency']):.2f}s)")
        print(f"  Avg Response Len:  {np.mean(self.metrics['response_length']):.1f} words")
        print()

        # Check for questions in responses
        questions_count = sum(1 for r in self.results if r["metrics"]["has_unwanted_question"])
        print(f"  Responses with Questions: {questions_count}/{len(self.results)} ({questions_count/len(self.results)*100:.1f}%)")
        print()

        # Category breakdown
        print("PERFORMANCE BY CATEGORY:")
        categories = {}
        for result in self.results:
            cat = result["category"]
            if cat not in categories:
                categories[cat] = {"precision": [], "recall": [], "keyword": [], "semantic": []}
            categories[cat]["precision"].append(result["metrics"]["retrieval_precision"])
            categories[cat]["recall"].append(result["metrics"]["retrieval_recall"])
            categories[cat]["keyword"].append(result["metrics"]["keyword_match"])
            categories[cat]["semantic"].append(result["metrics"]["semantic_similarity"])

        for cat, metrics in categories.items():
            print(f"  {cat:20s} - Precision: {np.mean(metrics['precision']):.2f} | Recall: {np.mean(metrics['recall']):.2f} | Keyword: {np.mean(metrics['keyword']):.2f}")

        print()
        print("=" * 80)

    def save_results(self):
        """Save detailed results to JSON"""
        output = {
            "summary": {
                "total_tests": len(self.results),
                "avg_precision": float(np.mean(self.metrics["retrieval_precision"])),
                "avg_recall": float(np.mean(self.metrics["retrieval_recall"])),
                "avg_keyword_match": float(np.mean(self.metrics["keyword_match"])),
                "avg_semantic_similarity": float(np.mean(self.metrics["semantic_similarity"])),
                "avg_latency": float(np.mean(self.metrics["latency"])),
                "avg_response_length": float(np.mean(self.metrics["response_length"]))
            },
            "detailed_results": self.results
        }

        with open("evaluation_results.json", "w") as f:
            json.dump(output, f, indent=2)

        print("Detailed results saved to: evaluation_results.json")
        print()

if __name__ == "__main__":
    evaluator = RAGEvaluator()
    evaluator.run_evaluation()
