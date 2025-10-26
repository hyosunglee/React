from common.sum import extractive_summary, generative_summary, update_meta
import numpy as np

# Test extractive_summary
text = "This is the first sentence. This is the second sentence. This is the third sentence."
summary = extractive_summary(text, 2)
print(f"Extractive Summary: {summary}")

# Test generative_summary
gen_summaries = generative_summary(None)
print(f"Generative Summaries: {gen_summaries}")

# Test update_meta
paper_id = "dummy_paper"
embedding = np.random.rand(384)
update_meta(paper_id, gen_summaries, ["highlight 1", "highlight 2"], ["tag1", "tag2"], embedding)
print(f"Meta file for {paper_id} updated.")
