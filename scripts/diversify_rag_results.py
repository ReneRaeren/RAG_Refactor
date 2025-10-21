import re
import numpy as np
from pyversity import diversify, Strategy
from typing import List, Dict, Any

def parse_rag_results(file_path: str) -> List[Dict[str, Any]]:
    """
    Parses a markdown file to extract RAG results including metadata.
    It expects a format with numbered documents, a 'final_blended_score',
    a metadata block, and a text block enclosed in ```.

    Args:
        file_path: Path to the markdown file.

    Returns:
        A list of dictionaries, where each dictionary represents a chunk
        with its text, score, and metadata.
    """
    chunks = []
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    in_chunks_section = False
    current_chunk = None
    in_text_block = False

    for line in lines:
        stripped_line = line.strip()

        if stripped_line.startswith('## Retrieved Chunks'):
            in_chunks_section = True
            continue
        if not in_chunks_section:
            continue
        if stripped_line.startswith('## LLM Interaction Logs'):
            if current_chunk: # Append the last chunk before breaking
                chunks.append(current_chunk)
            break

        # Start of a new chunk
        if re.match(r'^\d+\.\s+doc_id:', stripped_line):
            if current_chunk:
                chunks.append(current_chunk)
            current_chunk = {'metadata': '', 'text': ''}
            in_text_block = False

        if current_chunk is None:
            continue
        
        if stripped_line.startswith('```'):
            in_text_block = not in_text_block
            continue  # Don't include the ``` lines themselves

        if in_text_block:
            current_chunk['text'] += line
        else:
            current_chunk['metadata'] += line
            if 'final_blended_score:' in stripped_line:
                try:
                    score = float(stripped_line.split(':')[1].strip())
                    current_chunk['score'] = score
                except (ValueError, IndexError):
                    pass
    
    if current_chunk and current_chunk not in chunks:
        chunks.append(current_chunk)
        
    # Filter out any chunks that didn't parse correctly and strip whitespace
    valid_chunks = []
    for c in chunks:
        if 'score' in c and c.get('text'):
            c['metadata'] = c['metadata'].strip()
            c['text'] = c['text'].strip()
            if c['metadata'] and c['text']:
                valid_chunks.append(c)
            
    return valid_chunks


def main():
    """
    Main function to demonstrate pyversity for RAG result diversification.
    """
    # Path to your RAG query result file
    # Note: The user provided an absolute path, which is used here.
    # For portability, you might want to make this a command-line argument
    # or relative to the script's location.
    rag_result_file = '/Users/renebuttgen/Paper_review_V3/RAG_DOCLING_LIGHTRAG/query_working_dir/query_20251017T014011Z.md'
    
    print(f"Parsing RAG results from: {rag_result_file}")
    retrieved_chunks = parse_rag_results(rag_result_file)
    
    if not retrieved_chunks:
        print("No chunks were parsed. Please check the file format.")
        return

    print(f"Successfully parsed {len(retrieved_chunks)} chunks.")

    # --- Prepare data for pyversity ---
    
    # 1. Scores
    scores = np.array([chunk['score'] for chunk in retrieved_chunks])
    
    # 2. Embeddings
    # NOTE: The markdown file does not contain embeddings.
    # We will generate RANDOM embeddings here for demonstration purposes.
    # In a real application, you must use the actual embeddings for each chunk.
    embedding_dim = 768  # Example dimension, change to your model's dimension
    print(f"Generating random dummy embeddings of dimension {embedding_dim} for demonstration.")
    embeddings = np.random.randn(len(retrieved_chunks), embedding_dim)

    # --- Use pyversity to diversify ---
    
    k = 20  # The final number of chunks we want
    diversity = 0.5  # A balance between relevance (0.0) and diversity (1.0)
    
    print(f"\nDiversifying to {k} results with MMR (diversity={diversity})...")
    
    diversified_result = diversify(
        embeddings=embeddings,
        scores=scores,
        k=k,
        strategy=Strategy.MMR,
        diversity=diversity
    )
    
    diversified_indices = diversified_result.indices
    
    # --- Compare the results ---
    
    print("\n--- Top 5 Chunks (by original score) ---")
    # Sort original chunks by score to get the top 5
    top_k_indices = np.argsort(scores)[::-1][:k]
    for i, idx in enumerate(top_k_indices):
        chunk = retrieved_chunks[idx]
        print(f"{i+1}. Score: {chunk['score']:.4f}")
        print(f"   Text: {chunk['text'][:200]}...\n")

    print("\n--- Top 5 Diversified Chunks (selected by pyversity) ---")
    for i, idx in enumerate(diversified_indices[:5]): # Print only top 5 for brevity
        chunk = retrieved_chunks[idx]
        original_rank_list = np.where(top_k_indices == idx)[0]
        original_rank = original_rank_list[0] + 1 if len(original_rank_list) > 0 else 'N/A'
        print(f"{i+1}. Original_Rank: {original_rank}"
              f" | Score: {chunk['score']:.4f}")
        print(f"   Text: {chunk['text'][:200]}...\n")

    # --- Save the diversified results to a new file ---
    output_file_path = rag_result_file.replace('.md', '_diversified.md')
    print(f"\nSaving {k} diversified results to: {output_file_path}")

    with open(output_file_path, 'w', encoding='utf-8') as f:
        f.write("# Diversified RAG Results\n\n")
        f.write(f"Source file: `{rag_result_file}`\n\n")
        f.write(f"Diversified with `pyversity` using strategy=`{Strategy.MMR.name}`, `k={k}`, `diversity={diversity}`.\n\n")
        f.write("## Retrieved Chunks\n\n")
        
        for i, idx in enumerate(diversified_indices):
            chunk = retrieved_chunks[idx]
            
            f.write(f"### Diversified Rank: {i+1}\n\n")
            f.write(chunk['metadata'])
            f.write("\n\n```\n")
            f.write(chunk['text'])
            f.write("\n```\n\n")
            
    print("Diversified results saved successfully.")


if __name__ == "__main__":
    main()
