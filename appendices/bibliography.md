# Бібліографія (стартовий список)

> Стартовий перелік ключових робіт, згрупований за модулями. Поповнюється на етапі Research (Фаза 2).
> Перед цитуванням в уроці — звірити бібліографічні дані з першоджерелом.

## Фундамент та історія (01, 12)
- Chen et al. (2017). *Reading Wikipedia to Answer Open-Domain Questions* (DrQA).
- Guu et al. (2020). *REALM: Retrieval-Augmented Language Model Pre-Training*.
- Lewis et al. (2020). *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*.
- Izacard & Grave (2021). *Leveraging Passage Retrieval with Generative Models for Open Domain QA* (FiD).
- Borgeaud et al. (2022). *Improving Language Models by Retrieving from Trillions of Tokens* (RETRO).
- Izacard et al. (2022). *Atlas: Few-shot Learning with Retrieval Augmented Language Models*.
- Shi et al. (2023). *REPLUG: Retrieval-Augmented Black-Box Language Models*.
- Gao et al. (2023/2024). *Retrieval-Augmented Generation for Large Language Models: A Survey*.
- Liu et al. (2023). *Lost in the Middle: How Language Models Use Long Contexts*.
- Barnett et al. (2024). *Seven Failure Points When Engineering a RAG System*.
- Chan et al. (2024). *Don't Do RAG: When Cache-Augmented Generation is All You Need* (CAG). WWW 2025. arXiv:2412.15605.
- Wang et al. (2024). *Searching for Best Practices in Retrieval-Augmented Generation*. EMNLP 2024 main. https://aclanthology.org/2024.emnlp-main.981/
- Li et al. (2024). *Self-Route: Learned Routing between RAG and Long Context*. EMNLP 2024 Industry Track. arXiv:2407.16833.
- Yu, Xu & Akkiraju (2024). *OP-RAG: Query-aware Chunk Pruning for Long-Context RAG*. arXiv preprint 2409.01666 (NVIDIA).
- Lu, S. et al. (2025). *TurboRAG: Accelerating Retrieval-Augmented Generation with Pre-KV Caches*. EMNLP 2025 main, с. 6588–6601. DOI 10.18653/v1/2025.emnlp-main.334.
- Balaguer et al. (2024). *RAG vs Fine-tuning: Pipelines, Tradeoffs, and a Case Study on Medicine*. arXiv preprint 2401.08406 (не рецензовано).

## Інформаційний пошук (02)
- Sharifymoghaddam, Ge, Vasudeva & Lin (2026). *Lighting the Way for BRIGHT: Reproducible Baselines with Anserini, Pyserini, and RankLLM*. SIGIR 2026 Reproducibility Track — arXiv:2509.02558.
- Kuissi, Subrahmanyan, Thakur & Lin (2026). *Retrieval Evaluation Under Temporal Drift in Technical Documentation*. Findings of EMNLP 2026, 37517–37527.
- Weller et al. (2025/2026). *On the Theoretical Limitations of Embedding-Based Retrieval* (LIMIT). ICLR 2026 — arXiv:2508.21038.
- Dai & Callan (2019). *Context-Aware Sentence/Passage Term Importance Estimation For First Stage Retrieval* (DeepCT) — arXiv:1910.10687.
- Chapelle et al. (2009). *Expected Reciprocal Rank for Graded Relevance*. CIKM 2009.
- Voorhees (1999). *Overview of TREC 8*; Kantor & Voorhees (2000). *The TREC-5 Confusion Track*. Information Retrieval 2(2/3).
- ir-measures (2026). *Measures* і *Providers* — https://ir-measur.es/en/latest/measures.html ; https://ir-measur.es/en/latest/providers.html
- usnistgov/trec_eval — m_bpref.c — https://github.com/usnistgov/trec_eval/blob/master/m_bpref.c
- Robertson & Zaragoza (2009). *The Probabilistic Relevance Framework: BM25 and Beyond*.
- Manning, Raghavan, Schütze (2008). *Introduction to Information Retrieval*.
- Thakur et al. (2021). *BEIR: A Heterogeneous Benchmark for Zero-shot IR*.
- Muennighoff et al. (2023). *MTEB: Massive Text Embedding Benchmark*; Enevoldsen et al. (2025). *MMTEB*.
- Su et al. (2024). *BRIGHT: A Realistic and Challenging Benchmark for Reasoning-Intensive Retrieval*.
- Formal et al. (2021+). *SPLADE* (серія робіт); Lassance et al. (2024). *SPLADE-v3*.
- Nogueira et al. (2019). *Document Expansion by Query Prediction* (doc2query).
- Voorhees (2001). *The TREC Question Answering Track* (MRR).
- Järvelin & Kekäläinen (2002). *Cumulated Gain-Based Evaluation of IR Techniques* (nDCG).
- Buckley & Voorhees (2004). *Retrieval Evaluation with Incomplete Information* (bpref).
- Carterette (2012). *Multiple Testing in Statistical Analysis of Systems-Based IR Experiments*.
- Sakai (2014). *Statistical Reform in Information Retrieval?*
- Thakur et al. (2025). *FreshStack: Building Realistic Benchmarks for Evaluating Retrieval on Technical Documents*.
- Polyakov, Scells & Eickhoff (2026). *Understanding Wacky Weights: A Dissection of SPLADE's Learned Term Importance*.
- Formal et al. (2026). *SPARSEUP: Towards Better Recipes for Training Modern Learned Sparse Retrievers*.
- Venturini (2026). *The abc Index: Exact Retrieval for Learned Sparse Representations*.
- Chauhan & Agarwal (2026). *The Fusion Tax: A Diagnostic Analysis of When Hybrid Retrieval Hurts*.
- Rastogi (2026). *A Reliability Audit of Aggregated MTEB Scores*.
- Kochergin & Konovalov (2026). *Better Retrievers, Worse Labels*.
- Huo, Parry, Ganguly & Clarke (2026). *Optimal Re-Ranking Depth*.
- Agichtein, Clarke, Dhole & Stern (2026). *Can Programs Replace LLM Judges?*

## Chunking (04)
- Zhou et al. (2026). *Beyond Chunk-Then-Embed: A Comprehensive Taxonomy and Evaluation of Document Chunking Strategies for Information Retrieval*. SIGIR '26, 3081–3091 — arXiv:2602.16974.
- Kuehlkamp, Correa Saboia Moreira & Rund (2026). *Does Document Structure Help Dense Retrieval? A Placebo-Controlled Ablation* — arXiv:2610.10170.
- Caspari et al. (2026). *When Is Complex Chunking Worth It? A Multi-Objective Evaluation of Chunking Methods at Scale*. CIKM '26 — arXiv:2608.16586.
- Lu, Chen, Yen et al. (2026). *HiChunk: Evaluating and Enhancing RAG with Hierarchical Chunking*. ACL 2026 Long — arXiv:2509.11552.
- Saad et al. (2026). *SEISMOS: benchmarking chunking strategies for RAG*. NeurIPS 2026 (за коментарем arXiv) — arXiv:2612.17483.
- Qu, Tu & Bao (2024). *Is Semantic Chunking Worth the Computational Cost?* — arXiv:2410.13070.
- Mangla (2026). *Upgrade the Retriever First* — arXiv:2603.23533.
- Hou & Chen (2026). *ConTra: A Training Framework for Effective Contextual Retrieval via Prefix Generation* — arXiv:2611.34366.
- Conti et al. (2025). *Context is Gold to find the Gold Passage* (ConTEB/InSeNT) — arXiv:2505.24782.
- Brådland et al. (2025). *A New HOPE: Domain-agnostic Automatic Evaluation of Text Chunking*. SIGIR '25 — arXiv:2505.02171.
- Duarte et al. (2024). *LumberChunker: Long-Form Narrative Document Segmentation*. Findings of EMNLP 2024 — arXiv:2406.17526.
- Merola & Singh (2025). *Reconstructing Context*. KEIR @ ECIR 2025 — arXiv:2504.19754.
- Yumura (2026). *Does Contextual Retrieval Work in Japanese?* AQUA LLC TR-007 (не рецензовано).
- Yang (2026). *Structure-Aware Semantic Chunking with Title-Chain Prefixes* — arXiv:2608.00824.
- de Moura Júnior, Lelong & Blangero (2026). *Adaptive Chunking* — arXiv:2603.25333.
- Bhat et al. (2025). *Rethinking Chunk Size for Long-Document Retrieval* — arXiv:2505.21700.
- Ammar et al. (2025). *Optimizing Retrieval-Augmented Generation* — arXiv:2505.08445.
- Jayraj, Goyal & Goyal (2026). *Tree Navigation Without LLM Summaries* (NavTree) — arXiv:2610.06902.
- Laitenberger, Manning & Liu (2025). *Stronger Baselines for RAG with Long-Context LMs* (DOS RAG) — arXiv:2506.03989.
- Singh & Weems (2026). *Structure-Exploiting Hierarchical Retrieval for Long Narrative Documents* — arXiv:2611.29966.
- Lee, Chen, Furuta, Canny & Fischer (2024). *A Human-Inspired Reading Agent with Gist Memory of Very Long Contexts* (ReadAgent). ICML 2024 — arXiv:2402.09727.
- Chen et al. (2023). *Dense X Retrieval: What Retrieval Granularity Should We Use?*
- Sarthi et al. (2024). *RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval*.
- Günther et al. (2024). *Late Chunking: Contextual Chunk Embeddings Using Long-Context Embedding Models*.
- Anthropic (2024). *Introducing Contextual Retrieval* (інженерний блог).
- Stechin & Pasina (2025). *TRACE: A Complete Framework for RAG Pipeline Evaluation* (метрика, не лише фреймворк) — arXiv:2504.19376.

## Ембединги та індекси (05, 06)
- Reimers & Gurevych (2019). *Sentence-BERT*.
- Karpukhin et al. (2020). *Dense Passage Retrieval* (DPR).
- Wang et al. (2022/2024). *E5* (серія); Chen et al. (2024). *BGE M3-Embedding*.
- Kusupati et al. (2022). *Matryoshka Representation Learning*.
- Khattab & Zaharia (2020). *ColBERT*; Santhanam et al. (2022). *ColBERTv2*, *PLAID*.
- Dhulipala et al. (2024). *MUVERA: Multi-Vector Retrieval via Fixed Dimensional Encodings*.
- Weller et al. (2025). *On the Theoretical Limitations of Embedding-Based Retrieval* (LIMIT).
- Malkov & Yashunin (2016/2018). *HNSW*.
- Jégou et al. (2011). *Product Quantization for Nearest Neighbor Search*.
- Subramanya et al. (2019). *DiskANN*.
- Patel et al. (2024). *ACORN: Performant and Predicate-Agnostic Search Over Vector Embeddings and Structured Data*.

## Запити та reranking (08, 09)
- Gao et al. (2022). *Precise Zero-Shot Dense Retrieval without Relevance Labels* (HyDE).
- Zheng et al. (2023). *Take a Step Back* (step-back prompting).
- Nogueira & Cho (2019). *Passage Re-ranking with BERT*.
- Sun et al. (2023). *Is ChatGPT Good at Search? LLMs as Re-Ranking Agents* (RankGPT).
- Weller et al. (2025). *Rank1: Test-Time Compute for Reranking in Information Retrieval*.
- Jiang et al. (2023/2024). *LLMLingua* / *LongLLMLingua*.
- Xu et al. (2023). *RECOMP: Improving Retrieval-Augmented LMs with Compression*.
- Chirkova et al. (2025). *Provence: Efficient and Robust Context Pruning for RAG*.

## Генерація і достовірність (10, 11)
- Asai et al. (2023). *Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection*.
- Yan et al. (2024). *Corrective Retrieval Augmented Generation* (CRAG).
- Dhuliawala et al. (2023). *Chain-of-Verification Reduces Hallucination in LLMs*.
- Joren et al. (2025). *Sufficient Context: A New Lens on RAG Systems*.
- Xu et al. (2024). *Knowledge Conflicts for LLMs: A Survey*.
- Chroma (2025). *Context Rot* (технічний звіт).

## Просунуті патерни (12)
- Trivedi et al. (2023). *Interleaving Retrieval with Chain-of-Thought* (IRCoT).
- Jiang et al. (2023). *Active Retrieval Augmented Generation* (FLARE).
- Jeong et al. (2024). *Adaptive-RAG*.
- Wang et al. (2024). *Speculative RAG*.
- Gutiérrez et al. (2024/2025). *HippoRAG* / *From RAG to Memory* (HippoRAG 2).

## GraphRAG (13)
- Edge et al. (2024). *From Local to Global: A Graph RAG Approach to Query-Focused Summarization*.
- Microsoft Research (2024). *LazyGraphRAG*, *DRIFT Search* (блоги).
- Guo et al. (2024). *LightRAG: Simple and Fast Retrieval-Augmented Generation*.
- Peng et al. (2024). *Graph Retrieval-Augmented Generation: A Survey*.
- Rasmussen et al. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory*.

## Агентний RAG (14)
- Yao et al. (2023). *ReAct*.
- Singh et al. (2025). *Agentic Retrieval-Augmented Generation: A Survey*.
- Jin et al. (2025). *Search-R1: Training LLMs to Reason and Leverage Search Engines with RL*.
- Song et al. (2025). *R1-Searcher*; Chen et al. (2025). *ReSearch*; Zheng et al. (2025). *DeepResearcher*; Sun et al. (2025). *ZeroSearch*.
- Packer et al. (2023). *MemGPT: Towards LLMs as Operating Systems*.
- Anthropic (2024). *Model Context Protocol* — специфікація: https://modelcontextprotocol.io (окремо від блогу Contextual Retrieval; версії специфікації 2025-11-25, 2026-07-28); Anthropic (2025). *Effective context engineering for AI agents*.
- OpenAI / Anthropic / Google (2026). Офіційна документація prompt/context caching: platform.claude.com/docs/en/build-with-claude/prompt-caching; developers.openai.com/api/docs/guides/prompt-caching; ai.google.dev/gemini-api/docs/caching (тарифи — зріз станом на 2026-12).
- Wei et al. (2025). *BrowseComp*.

## Мультимодальний RAG (15)
- Faysse et al. (2024). *ColPali: Efficient Document Retrieval with Vision Language Models* (+ ViDoRe); модельні картки з метриками: https://huggingface.co/vidore/colpali, https://huggingface.co/vidore/colpali-v1.1 (nDCG@5 ≈ 81.5 — з results.json репозиторію, не зі статті).
- Yu et al. (2024). *VisRAG*.
- Ma et al. (2024). *Unifying Multimodal Retrieval via Document Screenshot Embedding* (DSE).

Доповнення після модульного циклу 15 (2026-12):
- Radford et al. (2021). *Learning Transferable Visual Models From Natural Language Supervision* (CLIP). ICML 2021. arXiv:2103.00020.
- Tschannen et al. (2025). *SigLIP 2: Multilingual Vision-Language Encoders…* arXiv:2502.14786.
- Liang et al. (2022). *Mind the Gap: Understanding the Modality Gap in Multi-modal Contrastive Representation Learning*. NeurIPS 2022.
- Jiang et al. (2024/2025). *VLM2Vec: Training Vision-Language Models for Massive Multimodal Embedding Tasks* (MMEB). ICLR 2025. arXiv:2410.05160.
- Zhang et al. (2025). *Bridging Modalities: Improving Universal Multimodal Retrieval by Multimodal Large Language Models* (GME). CVPR 2025.
- Xiao et al. (2025). *MIEB: Massive Image Embedding Benchmark*. ICCV 2025.
- Loison, Macé et al. (2026). *ViDoRe V3: A Comprehensive Evaluation of RAG in Complex Real-World Scenarios*. arXiv:2601.08620 + реліз-блог https://huggingface.co/blog/QuentinJG/introducing-vidore-v3
- de Souza P. Moreira et al. (2026). *Nemotron ColEmbed V2: Top-Performing Late Interaction Embedding Models for Visual Document Retrieval*. arXiv:2602.03992. (УВАГА: Table 6 подає D=4096 для 8B-v2; GB-цифри статті фактично GiB.)
- Yeroyan et al. (2026). *Visual RAG Toolkit: Scaling Multi-Vector Visual Retrieval…* SIGIR '26 Demonstrations, pp. 5245–5249. arXiv:2602.12510.
- Ma et al. (2025). *Towards Storage-Efficient Visual Document Retrieval* (Light-ColPali). arXiv:2506.04997.
- Xu et al. / NVIDIA (2025). *Llama Nemoretriever Colembed*. arXiv:2507.05513.
- Sun et al. (2025/2026). *VisRAG 2.0 / EVisRAG: Evidence-Guided Multi-Image Reasoning*. arXiv:2510.09733; ACM MM 2026.
- Bergum (2024). *Scaling ColPali to billions of PDFs with Vespa*. https://blog.vespa.ai/scaling-colpali-to-billions/
- Dong et al. (2025). *MMDocIR: Benchmarking Multimodal Retrieval for Long Documents*. EMNLP 2025. arXiv:2501.08828.
- Masry et al. (2025). *ChartQAPro*. arXiv:2504.05506. (Розбіжність версій: arXiv — «157 diverse sources», ACL Findings 2025 — «99».)
- Wang et al. (2024). *CharXiv: Charting Gaps in Realistic Chart Understanding in Multimodal LLMs*. NeurIPS 2024 D&B. arXiv:2406.18521.
- Nguyen et al. (2025). *SERVAL: Surprisingly Effective Zero-Shot Visual Document Retrieval*. arXiv:2509.15432.
- Yan et al. (2026). *Beyond the Grid: Layout-Informed Multi-Vector Retrieval* (ColParse). arXiv:2603.01666.
- Dhulipala et al. (2024). *MUVERA: Multi-Vector Retrieval via Fixed Dimensional Encodings*. NeurIPS 2024. arXiv:2405.19504.
- Radford et al. (2023). *Robust Speech Recognition via Large-Scale Weak Supervision* (Whisper). ICML 2023.
- Bain et al. (2023). *WhisperX: Time-Accurate Speech Transcription of Long-Form Audio*. Interspeech 2023.
- Wu et al. (2023). *CLAP: Large-scale Contrastive Language-Audio Pretraining*. ICASSP 2023. arXiv:2211.06687.
- Wu et al. (2025). *FLAM: Frame-Wise Language-Audio Modeling*. ICML 2025.
- Dong et al. (2024). *A Simple LLM Framework for Long-Range Video QA* (LLoVi). EMNLP 2024.
- Fan et al. (2024). *VideoAgent: Long-form Video Understanding with LLM as Agent*. ECCV 2024.
- Ma et al. (2025). *DrVideo: Document Retrieval Based Long Video Understanding*. CVPR 2025.
- Wang et al. (2025). *VideoTree: Adaptive Tree-based Video Representation*. CVPR 2025.
- Seo et al. (2026). *Natural-Language Temporal Grounding in Hour-Long Videos is a Search Problem* (ExtremeWhenBench). EMNLP 2026.
- Yu et al. (2024). *VideoRAG: Retrieval-Augmented Generation over Video Corpus*. Findings of ACL 2025. arXiv:2501.05874.
- Lee et al. (2026). *Rethinking RAG in Long Videos* (V-RAGBench, CARVE). arXiv:2606.13141.
- Wallat et al. (2025). *Correctness is not Faithfulness in RAG Attributions*. ICTR '25 (SIGIR NCIRI).

## Оцінювання та оптимізація (17, 18)
- Es et al. (2023). *RAGAS: Automated Evaluation of RAG*.
- Saad-Falcon et al. (2023). *ARES*.
- Zheng et al. (2023). *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*.
- Krishna et al. (2024). *FRAMES: Fact, Fetch, and Reason*.
- Yang et al. (2024). *CRAG — Comprehensive RAG Benchmark*.
- Friel et al. (2024). *RAGBench*.
- Khattab et al. (2023). *DSPy*; Agrawal et al. (2025). *GEPA: Reflective Prompt Evolution*.
- Zhang et al. (2024). *RAFT: Adapting Language Model to Domain Specific RAG*.
- Lin et al. (2023). *RA-DIT*; Wei et al. (2024). *InstructRAG*.

## Безпека (20)
- OWASP (2025). *Top 10 for LLM Applications*.
- Greshake et al. (2023). *Not What You've Signed Up For: Indirect Prompt Injection*.
- Zou et al. (2024). *PoisonedRAG*.
- Debenedetti et al. (2025). *Defeating Prompt Injections by Design* (CaMeL).
- Morris et al. (2023). *Text Embeddings Reveal (Almost) As Much As Text* (vec2text).
- Hines et al. (2024). *Defending Against Indirect Prompt Injection Attacks With Spotlighting*.
