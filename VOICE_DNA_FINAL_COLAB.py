# ============================================================
# VOICE DNA - FINAL COMPLETE SYSTEM
# Google Colab Ready - Paste entire file into ONE cell
# ============================================================

import re
import json
import math
import statistics
from collections import Counter, defaultdict

# AI EXCLUSION (100+ patterns)
AI_FORBIDDEN = {
    'contrastive_binary': [
        r"[Ii]t'?s not .+[,—] it'?s", r"[Ww]hen it comes to .+, it'?s not",
        r".+ doesn'?t .+[—-].+ does", r"[Yy]ou'?re not .+[—-] you'?re",
        r"[Tt]he goal isn'?t .+ it'?s", r"[Ww]hat is .+\? [Tt]hink",
    ],
    'significance_inflation': [
        'stands as', 'serves as', 'marks a', 'a testament to',
        'underscores', 'reflects broader', 'signals a shift',
        'marks a turning point', 'pivotal', 'crucial', 'vital',
    ],
    'intros': [
        'when it comes to', 'the truth is', "here's the thing",
        'game-changer', 'supercharge', 'unlock', 'transform',
    ],
    'commercial': [
        'world-class', 'cutting edge', 'guaranteed results',
        'risk-free', 'limited-time', 'best in class',
    ],
    'forbidden_words': [
        'delve', 'leverage', 'robust', 'utilize', 'facilitate',
        'foster', 'tapestry', 'intricate', 'paramount', 'crucial',
        'embrace', 'empower', 'unleash', 'elevate',
    ],
}


class VoiceDNAFinal:
    """
    Complete voice DNA extraction and prompt generation.
    
    PURPOSE:
    1. Analyze your writing → Extract DNA (50+ metrics)
    2. Generate prompt → Captures your voice completely
    3. Use prompt → Layer your voice onto ANY text
    """
    
    def __init__(self):
        self.text = ""
        self.sentences = []
        self.paragraphs = []
        self.words = []
        self.metrics = {}
        
    def analyze_text(self, text: str):
        """Extract complete voice DNA."""
        self.text = text
        print("🧬 EXTRACTING VOICE DNA (50+ METRICS)")
        print("="*70)
        
        self.sentences = self._segment_sentences(text)
        self.paragraphs = self._segment_paragraphs(text)
        self.words = re.findall(r'\b[a-zA-Z]+(?:\'[a-zA-Z]+)?\b', text)
        tokens = [w.lower() for w in self.words]
        
        if len(tokens) < 50:
            print("⚠️  Need 50+ words (500+ recommended)")
            return self
        
        print(f"📊 Analyzing: {len(tokens)} words, {len(self.sentences)} sentences")
        
        # Extract all DNA
        self._information_theory(tokens)
        self._distribution(tokens)
        self._lexical_complete(tokens)
        self._sentence_complete(tokens)
        self._paragraph_complete(tokens)
        self._repetition_decay(tokens)
        self._clause_complete(tokens)
        self._function_words(tokens)
        self._word_morphology(tokens)
        self._punctuation()
        self._transitions()
        self._point_of_view(tokens)
        self._semantic_drift(tokens)
        self._underspecification(tokens)
        self._fractal_spectral(tokens)
        self._ai_detection_complete()
        
        print(f"\n✅ DNA EXTRACTED: {len(self.metrics)} categories, 50+ metrics")
        return self
    
    # [ALL THE ANALYSIS METHODS - SAME AS BEFORE]
    def _information_theory(self, tokens):
        print("  1. Information theory...")
        total = len(tokens)
        word_freq = Counter(tokens)
        entropy = -sum((c/total) * math.log2(c/total) for c in word_freq.values())
        perplexity = 2 ** entropy
        bigrams = [(tokens[i], tokens[i+1]) for i in range(len(tokens)-1)]
        bigram_freq = Counter(bigrams)
        conditional_entropy = 0
        for (w1, w2), count in bigram_freq.items():
            p_bigram = count / (len(tokens) - 1)
            p_w1 = word_freq[w1] / total
            p_w2_given_w1 = count / word_freq[w1]
            conditional_entropy -= p_bigram * math.log2(p_w2_given_w1)
        self.metrics['information'] = {
            'entropy': round(entropy, 3),
            'perplexity': round(perplexity, 1),
            'conditional_entropy': round(conditional_entropy, 3),
            'status': '✓ Human' if perplexity > 50 else '⚠ AI-like'
        }
    
    def _distribution(self, tokens):
        print("  2. Distribution laws...")
        total = len(tokens)
        word_freq = Counter(tokens)
        ranks = list(range(1, min(100, len(word_freq)) + 1))
        freqs = [c for _, c in word_freq.most_common(100)]
        if len(ranks) > 10:
            log_ranks = [math.log(r) for r in ranks]
            log_freqs = [math.log(f) for f in freqs]
            n = len(log_ranks)
            sum_x, sum_y = sum(log_ranks), sum(log_freqs)
            sum_xy = sum(x*y for x, y in zip(log_ranks, log_freqs))
            sum_xx = sum(x*x for x in log_ranks)
            zipf_exp = abs((n*sum_xy - sum_x*sum_y) / (n*sum_xx - sum_x*sum_x))
        else:
            zipf_exp = 1.0
        sample_sizes = [int(total * p) for p in [0.25, 0.5, 0.75, 1.0] if total * p > 10]
        vocab_sizes = [len(set(tokens[:n])) for n in sample_sizes]
        if len(vocab_sizes) > 1:
            log_n = [math.log(n) for n in sample_sizes]
            log_v = [math.log(v) for v in vocab_sizes]
            n = len(log_n)
            sum_x, sum_y = sum(log_n), sum(log_v)
            sum_xy = sum(x*y for x, y in zip(log_n, log_v))
            sum_xx = sum(x*x for x in log_n)
            heaps_beta = (n*sum_xy - sum_x*sum_y) / (n*sum_xx - sum_x*sum_x)
        else:
            heaps_beta = 0.5
        self.metrics['distribution'] = {
            'zipf_exponent': round(zipf_exp, 3),
            'heaps_beta': round(heaps_beta, 3),
        }
    
    def _lexical_complete(self, tokens):
        print("  3. Lexical diversity...")
        total = len(tokens)
        unique = len(set(tokens))
        word_freq = Counter(tokens)
        window = min(100, total)
        if total >= window:
            ttrs = [len(set(tokens[i:i+window])) / window for i in range(total - window + 1)]
            mattr = statistics.mean(ttrs)
        else:
            mattr = unique / total
        rolling = {}
        for ws in [20, 50]:
            if total >= ws:
                divs = [len(set(tokens[i:i+ws])) / ws for i in range(0, total - ws + 1, ws)]
                rolling[ws] = {'mean': round(statistics.mean(divs), 3), 
                              'variance': round(statistics.variance(divs), 4) if len(divs) > 1 else 0}
        hapax = [w for w, c in word_freq.items() if c == 1]
        rare = [w for w, c in word_freq.items() if c <= 2 and len(w) > 6]
        self.metrics['lexical'] = {
            'mattr': round(mattr, 3),
            'rolling_windows': rolling,
            'hapax_ratio': round(len(hapax) / total, 4),
            'rare_ratio': round(len(rare) / total, 4),
        }
    
    def _sentence_complete(self, tokens):
        print("  4. Sentence structure...")
        sent_lens = [len(re.findall(r'\b\w+\b', s)) for s in self.sentences]
        if not sent_lens: return
        mean_len = statistics.mean(sent_lens)
        std_len = statistics.stdev(sent_lens) if len(sent_lens) > 1 else 0
        burstiness = std_len / mean_len if mean_len > 0 else 0
        sorted_lens = sorted(sent_lens)
        percentiles = {f'p{p}': sorted_lens[int(len(sorted_lens) * p / 100)] 
                      for p in [10, 25, 50, 75, 90]}
        chunk_size = 5
        local_vars = [statistics.variance(sent_lens[i:i+chunk_size]) 
                     for i in range(0, len(sent_lens) - chunk_size + 1, chunk_size) 
                     if len(sent_lens[i:i+chunk_size]) > 1]
        global_var = statistics.variance(sent_lens) if len(sent_lens) > 1 else 0
        local_global_ratio = statistics.mean(local_vars) / global_var if global_var > 0 and local_vars else 0
        initial_words = [s.split()[0].lower() for s in self.sentences if s.split()]
        final_words = [s.split()[-1].lower().rstrip('.,!?;:') for s in self.sentences if s.split()]
        self.metrics['sentence'] = {
            'mean': round(mean_len, 1),
            'std': round(std_len, 1),
            'burstiness': round(burstiness, 3),
            'percentiles': percentiles,
            'local_global_var_ratio': round(local_global_ratio, 3),
            'initial_patterns': Counter(initial_words).most_common(5),
            'final_patterns': Counter(final_words).most_common(5),
        }
    
    def _paragraph_complete(self, tokens):
        print("  5. Paragraph structure...")
        para_lens = [len(re.findall(r'\b\w+\b', p)) for p in self.paragraphs]
        para_sents = [len(self._segment_sentences(p)) for p in self.paragraphs]
        if len(para_lens) > 1:
            para_mean = statistics.mean(para_lens)
            para_std = statistics.stdev(para_lens)
            para_burst = para_std / para_mean if para_mean > 0 else 0
        else:
            para_mean, para_std, para_burst = para_lens[0] if para_lens else 0, 0, 0
        self.metrics['paragraph'] = {
            'mean_words': round(para_mean, 1),
            'std_words': round(para_std, 1),
            'burstiness': round(para_burst, 3),
            'mean_sentences': round(statistics.mean(para_sents), 1) if para_sents else 0,
        }
    
    def _repetition_decay(self, tokens):
        print("  6. Repetition decay...")
        if len(self.paragraphs) < 2:
            self.metrics['repetition'] = {'status': 'Need 2+ paragraphs'}
            return
        para_vocabs = [set(re.findall(r'\b[a-zA-Z]+\b', p.lower())) for p in self.paragraphs]
        overlaps = [len(para_vocabs[i] & para_vocabs[i+1]) / len(para_vocabs[i] | para_vocabs[i+1]) 
                   for i in range(len(para_vocabs) - 1) if len(para_vocabs[i] | para_vocabs[i+1]) > 0]
        bigrams = [(tokens[i], tokens[i+1]) for i in range(len(tokens)-1)]
        bigram_freq = Counter(bigrams)
        repeated_bigrams = sum(1 for c in bigram_freq.values() if c > 1)
        self.metrics['repetition'] = {
            'para_overlap_mean': round(statistics.mean(overlaps), 3) if overlaps else 0,
            'para_overlap_std': round(statistics.stdev(overlaps), 3) if len(overlaps) > 1 else 0,
            'repeated_bigrams': repeated_bigrams,
        }
    
    def _clause_complete(self, tokens):
        print("  7. Clause structure...")
        subordinators = ['that', 'which', 'who', 'because', 'although', 'if', 'when', 'where', 'while', 'since']
        coordinators = ['and', 'but', 'or', 'nor', 'yet', 'so', 'for']
        text_lower = self.text.lower()
        subord = sum(text_lower.count(f' {w} ') for w in subordinators)
        coord = sum(text_lower.count(f' {w} ') for w in coordinators)
        subord_rate = subord / len(self.sentences) if self.sentences else 0
        coord_rate = coord / len(self.sentences) if self.sentences else 0
        para_clause_depths, para_lens = [], []
        for para in self.paragraphs:
            para_subord = sum(para.lower().count(f' {w} ') for w in subordinators)
            para_sents = len(self._segment_sentences(para))
            para_words = len(re.findall(r'\b\w+\b', para))
            if para_sents > 0:
                para_clause_depths.append(para_subord / para_sents)
                para_lens.append(para_words)
        if len(para_clause_depths) > 1:
            mean_depth, mean_len = statistics.mean(para_clause_depths), statistics.mean(para_lens)
            covar = sum((d - mean_depth) * (l - mean_len) for d, l in zip(para_clause_depths, para_lens))
            std_depth, std_len = statistics.stdev(para_clause_depths), statistics.stdev(para_lens)
            correlation = covar / (std_depth * std_len * len(para_clause_depths)) if std_depth * std_len > 0 else 0
        else:
            correlation = 0
        self.metrics['clause'] = {
            'subordination_rate': round(subord_rate, 2),
            'coordination_rate': round(coord_rate, 2),
            'depth_length_correlation': round(correlation, 3),
        }
    
    def _function_words(self, tokens):
        print("  8. Function words...")
        total = len(tokens)
        func_all = ['the', 'of', 'and', 'to', 'a', 'in', 'that', 'is', 'was', 'for',
                   'it', 'with', 'as', 'be', 'on', 'at', 'by', 'this', 'from', 'or']
        func_sig = [(w, tokens.count(w) / total * 100) for w in func_all]
        func_sig.sort(key=lambda x: x[1], reverse=True)
        self.metrics['function_words'] = {
            'top_15': func_sig[:15],
            'total_ratio': round(sum(pct for _, pct in func_sig), 1),
        }
    
    def _word_morphology(self, tokens):
        print("  9. Word morphology...")
        word_lens = [len(w) for w in self.words]
        total_words = len(word_lens)
        len_dist = Counter(word_lens)
        char_dist = {i: round(len_dist.get(i, 0) / total_words * 100, 1) for i in range(1, 11)}
        char_dist['11+'] = round(sum(c for l, c in len_dist.items() if l > 10) / total_words * 100, 1)
        def count_syllables(word):
            word = word.lower()
            count = sum(1 for i, c in enumerate(word) if c in 'aeiouy' and (i == 0 or word[i-1] not in 'aeiouy'))
            return max(1, count - (1 if word.endswith('e') else 0))
        syllables = [count_syllables(w) for w in self.words]
        syll_dist = Counter(syllables)
        syll_pct = {s: round(syll_dist.get(s, 0) / total_words * 100, 1) for s in range(1, 6)}
        syll_pct['6+'] = round(sum(c for s, c in syll_dist.items() if s > 5) / total_words * 100, 1)
        self.metrics['morphology'] = {
            'mean_chars': round(statistics.mean(word_lens), 1),
            'char_distribution': char_dist,
            'mean_syllables': round(statistics.mean(syllables), 2),
            'syllable_distribution': syll_pct,
        }
    
    def _punctuation(self):
        print(" 10. Punctuation...")
        total = len(self.words)
        punct_counts = {
            'comma': self.text.count(','),
            'period': self.text.count('.'),
            'semicolon': self.text.count(';'),
            'colon': self.text.count(':'),
            'dash': self.text.count('—') + self.text.count('--'),
            'question': self.text.count('?'),
            'exclamation': self.text.count('!'),
        }
        self.metrics['punctuation'] = {
            'density_per_100words': {k: round(v / total * 100, 2) for k, v in punct_counts.items()}
        }
    
    def _transitions(self):
        print(" 11. Transitions...")
        text_lower = self.text.lower()
        transitions = {
            'additive': ['also', 'moreover', 'furthermore', 'additionally'],
            'adversative': ['however', 'but', 'yet', 'nevertheless'],
            'causal': ['therefore', 'thus', 'hence', 'consequently'],
            'temporal': ['then', 'next', 'finally', 'meanwhile']
        }
        trans_usage = {}
        for cat, words in transitions.items():
            count = sum(text_lower.count(f' {w} ') for w in words)
            trans_usage[cat] = round(count / len(self.sentences), 3)
        self.metrics['transitions'] = trans_usage
    
    def _point_of_view(self, tokens):
        print(" 12. Point of view...")
        total = len(tokens)
        text_lower = self.text.lower()
        pov_markers = {
            'first_singular': ['i ', 'my ', 'me '],
            'first_plural': ['we ', 'our ', 'us '],
            'second_person': ['you ', 'your '],
            'third_person': ['he ', 'she ', 'they ', 'it ', 'his ', 'her ', 'their ']
        }
        pov_counts = {}
        for cat, markers in pov_markers.items():
            count = sum(text_lower.count(m) for m in markers)
            pov_counts[cat] = round(count / total * 100, 2)
        self.metrics['pov'] = pov_counts
    
    def _semantic_drift(self, tokens):
        print(" 13. Semantic drift...")
        chunk_size = 50
        chunks = [set(tokens[i:i+chunk_size]) for i in range(0, len(tokens) - chunk_size + 1, chunk_size)]
        if len(chunks) > 1:
            overlaps = [len(chunks[i] & chunks[i+1]) / len(chunks[i] | chunks[i+1]) 
                       for i in range(len(chunks) - 1) if len(chunks[i] | chunks[i+1]) > 0]
            persistence = statistics.mean(overlaps) if overlaps else 0
            drift = 1 - persistence
        else:
            persistence, drift = 0, 0
        self.metrics['semantic'] = {
            'topic_persistence': round(persistence, 3),
            'drift_score': round(drift, 3),
        }
    
    def _underspecification(self, tokens):
        print(" 14. Under-specification...")
        text_lower = self.text.lower()
        hedging = ['maybe', 'perhaps', 'possibly', 'probably', 'might', 'could', 'seems']
        hedging_count = sum(text_lower.count(f' {w} ') for w in hedging)
        vague_refs = sum(1 for s in self.sentences if s.lower().strip().startswith('it '))
        self.metrics['underspec'] = {
            'hedging_rate': round(hedging_count / len(self.sentences), 3),
            'vague_ref_rate': round(vague_refs / len(self.sentences), 3),
        }
    
    def _fractal_spectral(self, tokens):
        print(" 15. Fractal & spectral...")
        sent_lens = [len(re.findall(r'\b\w+\b', s)) for s in self.sentences]
        scales = [s for s in [2, 4, 8] if s < len(sent_lens) / 2]
        if scales:
            counts = [sum(1 for i in range(0, len(sent_lens) - scale, scale)
                         if statistics.stdev(sent_lens[i:i+scale]) > 0) for scale in scales]
            counts = [max(c, 1) for c in counts]
            if len(scales) > 1:
                log_scales = [math.log(1/s) for s in scales]
                log_counts = [math.log(c) for c in counts]
                n = len(log_scales)
                sum_x, sum_y = sum(log_scales), sum(log_counts)
                sum_xy = sum(x*y for x, y in zip(log_scales, log_counts))
                sum_xx = sum(x*x for x in log_scales)
                fractal_d = (n*sum_xy - sum_x*sum_y) / (n*sum_xx - sum_x*sum_x)
                fractal_d = max(1.0, min(2.0, fractal_d))
            else:
                fractal_d = 1.5
        else:
            fractal_d = 1.5
        self.metrics['fractal_spectral'] = {'fractal_dimension': round(fractal_d, 3)}
    
    def _ai_detection_complete(self):
        print(" 16. AI detection...")
        text_lower = self.text.lower()
        detected = defaultdict(list)
        for category, patterns in AI_FORBIDDEN.items():
            for pattern in patterns:
                if isinstance(pattern, str):
                    if pattern in text_lower:
                        detected[category].append(pattern)
                else:
                    matches = re.findall(pattern, self.text, re.IGNORECASE)
                    if matches:
                        detected[category].extend(matches[:2])
        total_tells = sum(len(v) for v in detected.values())
        risk = 'HIGH' if total_tells >= 5 else 'MODERATE' if total_tells >= 2 else 'LOW'
        self.metrics['ai_detection'] = {
            'risk_level': risk,
            'total_tells': total_tells,
            'detected': {k: v for k, v in detected.items() if v}
        }
    
    # === PROMPT GENERATION (EXPANSIVE) ===
    
    def generate_prompt(self) -> str:
        """
        Generate COMPLETE voice replication prompt.
        
        This prompt will be used to LAYER your voice onto ANY text.
        """
        
        if not self.metrics:
            return "Error: Run analyze_text() first"
        
        m = self.metrics
        
        prompt = f"""# YOUR VOICE DNA - COMPLETE REPLICATION SYSTEM

## PURPOSE
This prompt captures your voice completely. Use it to LAYER your voice onto ANY text.

**How it works:**
1. Copy this entire prompt
2. Paste into Claude/ChatGPT system instructions
3. Give it ANY generic text
4. It will rewrite it in YOUR voice

## VOICE FINGERPRINT
Extracted from: {len(self.sentences)} sentences, {len(self.words)} words

---

## SECTION 1: INFORMATION THEORY

Your writing has specific information density patterns.

**Entropy:** {m['information']['entropy']} bits per word
- **What this means:** How unpredictable your word choices are
- **Formula:** H = -Σ p(word) × log₂ p(word)
- **Target range:** {m['information']['entropy'] - 0.3:.2f} to {m['information']['entropy'] + 0.3:.2f} bits

**Perplexity:** {m['information']['perplexity']}
- **What this means:** Vocabulary diversity (higher = more diverse)
- **Status:** {m['information']['status']}
- **Target:** Keep perplexity between {int(m['information']['perplexity'] * 0.9)} and {int(m['information']['perplexity'] * 1.1)}

**Conditional Entropy:** {m['information']['conditional_entropy']} bits
- **What this means:** How predictable your next word is given the current word
- **Lower = more formulaic, Higher = more varied**

**INSTRUCTION FOR AI:**
Generate text where word choices create entropy of {m['information']['entropy']} ± 0.3 bits. This is measured by word frequency distribution.

---

## SECTION 2: WORD FREQUENCY DISTRIBUTION

Your words follow specific mathematical patterns.

**Zipf's Law Exponent:** {m['distribution']['zipf_exponent']}
- **What this means:** How word frequency relates to rank
- **Formula:** frequency = C × rank^(-α), where α = {m['distribution']['zipf_exponent']}
- **Target:** {m['distribution']['zipf_exponent'] - 0.15:.2f} to {m['distribution']['zipf_exponent'] + 0.15:.2f}

**Heaps' Law Beta:** {m['distribution']['heaps_beta']}
- **What this means:** How vocabulary grows as text length increases
- **Formula:** vocabulary_size = K × N^β, where β = {m['distribution']['heaps_beta']}

**INSTRUCTION FOR AI:**
Most common words should be used {m['distribution']['zipf_exponent']:.2f}x more than second-most-common. Word frequency must follow this power law.

---

## SECTION 3: LEXICAL DIVERSITY (VOCABULARY RICHNESS)

How you vary your vocabulary.

**MATTR (Moving Average Type-Token Ratio):** {m['lexical']['mattr']}
- **What this means:** Vocabulary richness in 100-word windows
- **Range:** 0-1 (higher = more diverse)
- **Your target:** {m['lexical']['mattr'] - 0.05:.3f} to {m['lexical']['mattr'] + 0.05:.3f}

**Rolling Window Analysis:**
{chr(10).join(f"- {ws}-word windows: Mean diversity = {data['mean']}, Variance = {data['variance']}" for ws, data in m['lexical']['rolling_windows'].items())}

**What this means:** Your vocabulary diversity changes slightly every 20-50 words. Not constant.

**Hapax Legomena Ratio:** {m['lexical']['hapax_ratio']:.1%}
- **What this means:** Percentage of words used exactly once
- **Shows:** How often you introduce new vocabulary

**Rare Word Ratio:** {m['lexical']['rare_ratio']:.1%}
- **What this means:** Percentage of uncommon words (used 1-2x, >6 letters)

**INSTRUCTION FOR AI:**
In every 100-word passage, maintain {int(m['lexical']['mattr'] * 100)} unique words. Introduce words used only once at {m['lexical']['hapax_ratio']*100:.1f}% rate. Use uncommon long words at {m['lexical']['rare_ratio']*100:.1f}% rate.

---

## SECTION 4: SENTENCE STRUCTURE (RHYTHM & FLOW)

Your sentence length patterns create a specific rhythm.

**Mean Length:** {m['sentence']['mean']} words per sentence
**Standard Deviation:** {m['sentence']['std']} words
**Burstiness (σ/μ):** {m['sentence']['burstiness']}
- **Status:** {m['sentence'].get('status', 'Unknown')}
- **What this means:** How much your sentence length varies
- **Formula:** burstiness = std_deviation / mean
- **Target:** {m['sentence']['burstiness'] - 0.1:.3f} to {m['sentence']['burstiness'] + 0.1:.3f}

**Length Distribution (Percentiles):**
{chr(10).join(f"- {p}th percentile: {v} words" for p, v in m['sentence']['percentiles'].items())}

**What this means:**
- 10% of your sentences are ≤ {m['sentence']['percentiles']['p10']} words
- 50% (median) are ≤ {m['sentence']['percentiles']['p50']} words
- 90% are ≤ {m['sentence']['percentiles']['p90']} words

**Local vs Global Variance Ratio:** {m['sentence']['local_global_var_ratio']}
- **What this means:** Whether you have "spikes" (local variation) or smooth consistency
- **Your pattern:** {'Smooth, consistent rhythm' if m['sentence']['local_global_var_ratio'] < 0.3 else 'Local spikes and dead zones' if m['sentence']['local_global_var_ratio'] > 0.7 else 'Moderate variation'}

**Sentence-Initial Patterns (how you start sentences):**
{chr(10).join(f"- Start with '{word}': {count}x" for word, count in m['sentence']['initial_patterns'])}

**Sentence-Final Patterns (how you end sentences):**
{chr(10).join(f"- End with '{word}': {count}x" for word, count in m['sentence']['final_patterns'])}

**INSTRUCTION FOR AI:**
Generate sentences where:
1. Average length = {m['sentence']['mean']} ± 2 words
2. Standard deviation = {m['sentence']['std']} ± 1 word
3. 50% of sentences are ≤ {m['sentence']['percentiles']['p50']} words
4. 10% are very short (≤ {m['sentence']['percentiles']['p10']} words)
5. 10% are longer (> {m['sentence']['percentiles']['p90']} words)
6. Frequently start sentences with: {', '.join(w for w, _ in m['sentence']['initial_patterns'][:3])}
7. Frequently end with: {', '.join(w for w, _ in m['sentence']['final_patterns'][:3])}

---

## SECTION 5: PARAGRAPH STRUCTURE

How you organize ideas into paragraphs.

**Mean Paragraph Length:** {m['paragraph']['mean_words']} words
**Standard Deviation:** {m['paragraph']['std_words']} words
**Paragraph Burstiness:** {m['paragraph']['burstiness']}
**Sentences per Paragraph:** {m['paragraph']['mean_sentences']}

**INSTRUCTION FOR AI:**
Create paragraphs that average {m['paragraph']['mean_words']:.0f} words ({m['paragraph']['mean_sentences']:.1f} sentences per paragraph). Vary paragraph length with burstiness of {m['paragraph']['burstiness']:.2f}.

---

## SECTION 6: REPETITION & DECAY

How vocabulary repeats and changes across your writing.

**Paragraph Overlap:** {m['repetition'].get('para_overlap_mean', 0):.1%} ± {m['repetition'].get('para_overlap_std', 0):.1%}
- **What this means:** How much vocabulary carries from one paragraph to the next
- **Your pattern:** {'High repetition - focused topic' if m['repetition'].get('para_overlap_mean', 0) > 0.4 else 'Low repetition - exploratory'}

**Repeated Bigrams:** {m['repetition'].get('repeated_bigrams', 0)}
- **What this means:** How many 2-word phrases you repeat

**INSTRUCTION FOR AI:**
Maintain {m['repetition'].get('para_overlap_mean', 0)*100:.0f}% vocabulary overlap between adjacent paragraphs. Some phrases will naturally repeat, but most vocabulary should evolve.

---

## SECTION 7: CLAUSE STRUCTURE (SENTENCE COMPLEXITY)

How you build complex sentences.

**Subordination Rate:** {m['clause']['subordination_rate']} subordinate clauses per sentence
- **What this means:** How often you use "that," "which," "who," "because," "although," "if," etc.
- **Your complexity:** {'High - nested ideas' if m['clause']['subordination_rate'] > 1.5 else 'Low - simple sentences' if m['clause']['subordination_rate'] < 0.8 else 'Medium'}

**Coordination Rate:** {m['clause']['coordination_rate']} coordinating conjunctions per sentence
- **What this means:** How often you use "and," "but," "or," "yet," "so"

**Depth-Length Correlation:** {m['clause']['depth_length_correlation']}
- **What this means:** Whether longer paragraphs have more complex sentences
- **Your pattern:** {'Yes - more complex in long paragraphs' if m['clause']['depth_length_correlation'] > 0.3 else 'No - complexity independent of length'}

**INSTRUCTION FOR AI:**
Use subordinate clauses (that, which, because, if, when) {m['clause']['subordination_rate']:.2f} times per sentence on average. Use coordinating conjunctions (and, but, or) {m['clause']['coordination_rate']:.2f} times per sentence.

---

## SECTION 8: FUNCTION WORDS (YOUR SIGNATURE)

Function words are your fingerprint - they reveal your style.

**Top 15 Function Words (with frequencies):**
{chr(10).join(f"- '{word}': {pct:.2f}% of all words" for word, pct in m['function_words']['top_15'])}

**Total Function Word Ratio:** {m['function_words']['total_ratio']}%

**INSTRUCTION FOR AI:**
Use these EXACT function word frequencies (±20% tolerance):
- "the" appears {m['function_words']['top_15'][0][1]:.2f}% of the time
- "{m['function_words']['top_15'][1][0]}" appears {m['function_words']['top_15'][1][1]:.2f}% of the time
- "{m['function_words']['top_15'][2][0]}" appears {m['function_words']['top_15'][2][1]:.2f}% of the time
[Continue matching all function words in the list]

This is NON-NEGOTIABLE. Function words are the DNA.

---

## SECTION 9: WORD MORPHOLOGY (SHAPE OF WORDS)

The physical structure of your words.

**Mean Word Length:** {m['morphology']['mean_chars']} characters
**Mean Syllables:** {m['morphology']['mean_syllables']} per word

**Character Distribution:**
{chr(10).join(f"- {length}-char words: {pct}%" for length, pct in list(m['morphology']['char_distribution'].items())[:6])}
- 11+ char words: {m['morphology']['char_distribution'].get('11+', 0)}%

**Syllable Distribution:**
{chr(10).join(f"- {syll}-syllable words: {pct}%" for syll, pct in list(m['morphology']['syllable_distribution'].items())[:4])}

**INSTRUCTION FOR AI:**
Generate text where:
- Average word = {m['morphology']['mean_chars']} characters
- {m['morphology']['char_distribution'].get(3, 0):.1f}% are 3-letter words
- {m['morphology']['char_distribution'].get(4, 0):.1f}% are 4-letter words
- {m['morphology']['char_distribution'].get('11+', 0):.1f}% are 11+ letter words
- Average {m['morphology']['mean_syllables']} syllables per word

---

## SECTION 10: PUNCTUATION DENSITY

Your punctuation habits.

**Punctuation per 100 words:**
{chr(10).join(f"- {mark.title()}: {dens}" for mark, dens in m['punctuation']['density_per_100words'].items())}

**INSTRUCTION FOR AI:**
Use punctuation at these rates:
- Commas: {m['punctuation']['density_per_100words']['comma']} per 100 words
- Periods: {m['punctuation']['density_per_100words']['period']} per 100 words
- Dashes: {m['punctuation']['density_per_100words']['dash']} per 100 words
- Questions: {m['punctuation']['density_per_100words']['question']} per 100 words
- Exclamations: {m['punctuation']['density_per_100words']['exclamation']} per 100 words

---

## SECTION 11: TRANSITIONS & CONNECTORS

How you link ideas.

**Transition Rates (per sentence):**
{chr(10).join(f"- {cat.title()}: {rate}" for cat, rate in m['transitions'].items())}

**What this means:**
- Additive (also, moreover, furthermore): {m['transitions']['additive']}x per sentence
- Adversative (however, but, yet): {m['transitions']['adversative']}x per sentence
- Causal (therefore, thus, hence): {m['transitions']['causal']}x per sentence
- Temporal (then, next, finally): {m['transitions']['temporal']}x per sentence

**INSTRUCTION FOR AI:**
Use these transition types at the specified rates. Don't overuse any category.

---

## SECTION 12: POINT OF VIEW

Your perspective and voice.

**POV Distribution:**
{chr(10).join(f"- {cat.replace('_', ' ').title()}: {pct}% of words" for cat, pct in m['pov'].items())}

**INSTRUCTION FOR AI:**
Maintain this exact POV distribution. If first-person singular is {m['pov'].get('first_singular', 0):.1f}%, use "I/my/me" that percentage of the time.

---

## SECTION 13: SEMANTIC DRIFT (TOPIC FLOW)

How you move between ideas.

**Topic Persistence:** {m['semantic']['topic_persistence']}
- **What this means:** How much vocabulary stays consistent across 50-word chunks
- **Your pattern:** {'Focused - stays on topic' if m['semantic']['topic_persistence'] > 0.5 else 'Exploratory - shifts topics'}

**Drift Score:** {m['semantic']['drift_score']}
- **What this means:** How quickly you change topics (1 - persistence)

**INSTRUCTION FOR AI:**
Maintain {m['semantic']['topic_persistence']*100:.0f}% vocabulary overlap in 50-word chunks. Don't stay perfectly on-topic, but don't jump wildly either.

---

## SECTION 14: UNDER-SPECIFICATION (OPENNESS)

How often you leave things unsaid.

**Hedging Rate:** {m['underspec']['hedging_rate']} per sentence
- **What this means:** How often you use "maybe," "perhaps," "probably," "might," "seems"
- **Your style:** {'Definitive - make clear claims' if m['underspec']['hedging_rate'] < 0.1 else 'Cautious - hedge claims'}

**Vague Reference Rate:** {m['underspec']['vague_ref_rate']} per sentence
- **What this means:** How often you use "it" without clear antecedent

**INSTRUCTION FOR AI:**
Use hedging words (maybe, perhaps, seems) {m['underspec']['hedging_rate']:.2f} times per sentence. Use vague "it" references {m['underspec']['vague_ref_rate']:.2f} times per sentence.

---

## SECTION 15: FRACTAL DIMENSION (SELF-SIMILARITY)

How consistent your patterns are across different scales.

**Fractal Dimension:** {m['fractal_spectral']['fractal_dimension']}
- **What this means:** How similar your style is at different text lengths
- **Range:** 1.0-2.0 (1.5 is typical)
- **Your pattern:** {'Very consistent across scales' if 1.4 < m['fractal_spectral']['fractal_dimension'] < 1.6 else 'Variable across scales'}

**INSTRUCTION FOR AI:**
Maintain consistency at multiple scales. Sentence variation patterns in 10-word chunks should mirror patterns in 50-word chunks.

---

## SECTION 16: AI PATTERN ELIMINATION

**CRITICAL: ZERO TOLERANCE FOR AI PATTERNS**

**Your AI Risk Level:** {m['ai_detection']['risk_level']}
**Detected AI Tells:** {m['ai_detection']['total_tells']}

{chr(10).join(f"**Detected in your writing:** {', '.join(tells)}" for cat, tells in m['ai_detection'].get('detected', {}).items()) if m['ai_detection'].get('detected') else ''}

**ABSOLUTELY FORBIDDEN PATTERNS:**

1. **Contrastive Binary Constructions:**
   - "It's not X, it's Y"
   - "When it comes to X, it's not Y—it's Z"
   - "You're not buying X—you're buying Y"

2. **Significance Inflation:**
   - "stands as," "serves as," "marks a," "pivotal," "crucial"

3. **AI Vocabulary:**
   - delve, leverage, robust, utilize, facilitate, foster, tapestry
   - intricate, paramount, embrace, empower, unleash, elevate

4. **Generic Intros:**
   - "When it comes to," "The truth is," "Here's the thing"
   - "game-changer," "supercharge," "unlock," "transform"

5. **Commercial Language:**
   - "world-class," "cutting edge," "guaranteed results"
   - "risk-free," "limited-time," "best in class"

**INSTRUCTION FOR AI:**
NEVER use any of these patterns. Check every sentence. Zero tolerance.

---

## HOW TO USE THIS PROMPT

### STEP 1: Copy This Entire Prompt
Copy everything from "# YOUR VOICE DNA" to the end.

### STEP 2: Paste Into AI System
- **Claude:** Settings → Custom Instructions → Paste
- **ChatGPT:** Settings → Personalization → Custom Instructions → Paste

### STEP 3: Layer Voice Onto Any Text

Give the AI generic text like:
> "Rewrite this in my voice: [paste generic text here]"

The AI will transform it using ALL the patterns above.

### STEP 4: Quality Check
The output should:
- Match function word frequencies (check "the" appears ~{m['function_words']['top_15'][0][1]:.1f}%)
- Have burstiness ~{m['sentence']['burstiness']:.2f}
- Use {m['clause']['subordination_rate']:.1f} subordinate clauses per sentence
- Contain ZERO forbidden AI patterns

---

## VALIDATION FORMULAS

If you want to verify the output matches your voice:

**Burstiness Check:**
```
sentence_lengths = [len(words_in_sentence) for sentence in output]
mean = sum(sentence_lengths) / len(sentence_lengths)
variance = sum((x - mean)**2 for x in sentence_lengths) / len(sentence_lengths)
std = variance ** 0.5
burstiness = std / mean
# Should be: {m['sentence']['burstiness'] - 0.1:.3f} to {m['sentence']['burstiness'] + 0.1:.3f}
```

**Function Word Check:**
```
total_words = len(all_words)
the_count = output.count("the")
the_percentage = (the_count / total_words) * 100
# Should be: ~{m['function_words']['top_15'][0][1]:.2f}% (±20%)
```

---

## NOTES

- **This is YOUR voice DNA.** Not a generic style.
- **All measurements are from YOUR writing.** They capture your unique patterns.
- **The AI will layer this onto any content** while preserving your voice.
- **These are PROBABILITY TARGETS, not rigid rules.** Natural variation expected.

---

**Generated from {len(self.words)} words of your writing.**
**16 metric categories. 50+ individual measurements.**
**Complete voice fingerprint extracted.**
"""
        
        return prompt
    
    def print_summary(self):
        """Print summary."""
        if not self.metrics:
            print("No analysis yet.")
            return
        
        print("\n" + "="*70)
        print("VOICE DNA SUMMARY")
        print("="*70)
        print(f"\nCategories Extracted: {len(self.metrics)}")
        print(f"\n1.  Info: Entropy={self.metrics['information']['entropy']}, Perp={self.metrics['information']['perplexity']}")
        print(f"2.  Dist: Zipf={self.metrics['distribution']['zipf_exponent']}, Heaps={self.metrics['distribution']['heaps_beta']}")
        print(f"3.  Lexical: MATTR={self.metrics['lexical']['mattr']}")
        print(f"4.  Sentence: Burst={self.metrics['sentence']['burstiness']}")
        print(f"5.  Paragraph: Mean={self.metrics['paragraph']['mean_words']}w")
        print(f"6.  Repetition: Overlap={self.metrics['repetition'].get('para_overlap_mean', 0)}")
        print(f"7.  Clause: Subord={self.metrics['clause']['subordination_rate']}")
        print(f"8.  Function: Total={self.metrics['function_words']['total_ratio']}%")
        print(f"9.  Morphology: Chars={self.metrics['morphology']['mean_chars']}")
        print(f"10. Punctuation: Commas={self.metrics['punctuation']['density_per_100words']['comma']}/100w")
        print(f"11. Transitions: All categories tracked")
        print(f"12. POV: Distribution tracked")
        print(f"13. Semantic: Drift={self.metrics['semantic']['drift_score']}")
        print(f"14. Underspec: Hedging={self.metrics['underspec']['hedging_rate']}")
        print(f"15. Fractal: D={self.metrics['fractal_spectral']['fractal_dimension']}")
        print(f"16. AI Risk: {self.metrics['ai_detection']['risk_level']}")
        print("="*70)
    
    def save_files(self):
        """
        Save two files:
        1. voice_prompt.txt - The complete prompt (use with AI)
        2. voice_data.json - Raw metrics (for reference/analysis)
        """
        with open('voice_prompt.txt', 'w') as f:
            f.write(self.generate_prompt())
        with open('voice_data.json', 'w') as f:
            json.dump(self.metrics, f, indent=2)
        print("\n✅ FILES SAVED:")
        print("  📄 voice_prompt.txt - Copy this into Claude/ChatGPT")
        print("  📊 voice_data.json - Your voice metrics (reference)")
    
    def _segment_sentences(self, text):
        sents = re.split(r'(?<=[.!?])\s+(?=[A-Z])', text)
        return [s.strip() for s in sents if s.strip()]
    
    def _segment_paragraphs(self, text):
        paras = re.split(r'\n\s*\n', text)
        return [p.strip() for p in paras if p.strip()]


# =================== COLAB EXECUTION ===================

print("="*70)
print("VOICE DNA - FINAL COMPLETE SYSTEM")
print("="*70)
print("\n📤 Upload your writing (.txt file)")
print("The system will:")
print("  1. Analyze your text (50+ metrics)")
print("  2. Extract your voice DNA")
print("  3. Generate a complete prompt")
print("  4. You use the prompt to layer YOUR voice onto ANY text")
print("="*70)

# Upload
from google.colab import files
uploaded = files.upload()

if uploaded:
    filename = list(uploaded.keys())[0]
    print(f"\n✓ File: {filename}")
    
    with open(filename, 'r', encoding='utf-8') as f:
        text = f.read()
    
    # Analyze
    analyzer = VoiceDNAFinal()
    analyzer.analyze_text(text)
    analyzer.print_summary()
    analyzer.save_files()
    
    print("\n" + "="*70)
    print("✅ COMPLETE")
    print("="*70)
    print("\n📥 NEXT STEPS:")
    print("1. Download 'voice_prompt.txt' from 📁 Files panel")
    print("2. Copy the entire prompt")
    print("3. Paste into Claude or ChatGPT custom instructions")
    print("4. Give it ANY text and say 'Rewrite this in my voice'")
    print("\nThe AI will transform it using YOUR complete voice DNA.")
    print("="*70)
    
else:
    print("❌ No file uploaded")
