# Screening record (PRISMA 2020)

The full list of queries is in `queries.csv`, and every screened record with its decision is in `screened_records.csv`.

| Stage | n | Notes |
|---|---|---|
| Records from database queries | 1,480 | 74 OpenAlex queries run on 23 Nov 2026: 28 system strand, 46 background strand (22 of them limited to type:article), 20 records per query; see queries.csv |
| Records from other sources | 10 | Seed papers from the course protocol (listed below) |
| Duplicates removed | 246 | Matched on DOI, otherwise on normalised title |
| Screened (title and abstract) | 1,244 | 1,180 excluded |
| Assessed for eligibility | 64 | Full text read for all 46 included studies (re-extraction from full texts, 28 Nov 2026) |
| Excluded: outside window | 6 | ICIC 2024 education chatbot (24 Oct 2024); ICIC 2024 taharah chatbot (24 Oct 2024); ThaiNutriChat (Oct 2024); JISKA herbal RAG (25 Sep 2024); JITK Quran RAG (19 Nov 2024); TEKNOSAINS academic chatbot (issue dated 31 Jan 2027) |
| Excluded: no generative retrieval component | 5 | Indonesian academic-regulation RAG architecture, generation specified but not implemented (10.26798/jiss.v5i1.2814; excluded on full-text re-check, 28 Nov 2026); Qur'anic tafsir SBERT + BERT-QA (10.47738/jads.v7i1.1000); ITEBIS IndoBERT extractive reader (10.15294/rji.v4i2.62938); Malay clinical history-taking, fine-tuning only (10.3389/fmed.2026.1895321); Indonesian Quran QA dataset construction (10.1016/j.nlp.2026.100228) |
| Excluded: out of domain | 4 | Komodo-7B population administration; JSAI technical-domain retrieval; Unila PPID public information; JITTER academic + government services |
| Excluded: not a Southeast Asian language | 1 | Aftina Islamic fatwa (Egypt) |
| Excluded: insufficient information | 2 | Vietnamese mental-health adaptive RAG (LNCS, no abstract or full text accessible); J-AISE student consultation chatbot (DOI 10.30811/jaise.v6i1.8875 not registered, full text not retrieved) |
| Included | 46 | Education 24, health 14, religion 8; Indonesian 37, Vietnamese 6, Thai 3 |

The DOI printed on seed paper No. 9 (Ahadi et al., 10.30811/jaise.v5i2.7005) is not registered with Crossref or doi.org, so it is cited by URL.

## Seed papers (records from other sources)

All ten seed papers met the eligibility criteria and are among the 46 included studies. Reference numbers follow the manuscript.

| Seed | Ref | Study | Venue | DOI |
|---|---|---|---|---|
| 1 | [39] | Nguyen and Quan, URAG: unified hybrid RAG for university admission chatbots (HCMUT) | SOICT 2024, Springer CCIS 2351 | 10.1007/978-981-96-4285-4_7 |
| 2 | [48] | Salman et al., RAG for a campus service and information chatbot | INOVTEK Polbeng Seri Informatika 11(1) | 10.35314/3y9hy151 |
| 3 | [65] | Nurtantyana et al., contextual chat interactions with RAG for learning hadith | IJEECS 39(2) | 10.11591/ijeecs.v39.i2.pp987-995 |
| 4 | [38] | Thetbanthad et al., generative AI for prescription-label identification for older adults (Thailand) | Journal of Imaging 11(1) | 10.3390/jimaging11010011 |
| 5 | [72] | Tanwir et al., locally grounded RAG chatbot for stunting prevention consultation | JUTIF 7(2) | 10.52436/1.jutif.2026.7.2.5459 |
| 6 | [73] | Abdurrazzaq et al., Indonesian chatbot for disease diagnosis using RAG | INOVTEK Polbeng Seri Informatika 10(3) | 10.35314/9nnkn955 |
| 7 | [35] | Tangchitnob et al., structuring Thai medical documents with SNOMED CT and LLMs | PLOS Digital Health | 10.1371/journal.pdig.0001791 |
| 8 | [40] | Ma et al., REBot: from RAG to CatRAG with semantic enrichment and graph routing | MIWAI 2025, Springer LNCS 16354 | 10.1007/978-981-95-4960-3_35 |
| 9 | [32] | Ahadi et al., RAG in a web-based QA system for fiqh books | J-AISE 5(2) | printed DOI 10.30811/jaise.v5i2.7005 is unregistered; https://e-jurnal.pnl.ac.id/JAISE/article/view/7005 |
| 10 | [74] | Qoniah and Ramadhani, optimisation of the Feminacare chatbot with SeaLLM | IJIRSE 5(1) | 10.57152/ijirse.v5i1.2043 |

Five seeds were not returned by the database queries: seeds 1 and 8 (Springer proceedings), seed 7 (PLOS), and seeds 9 and 10 (national journals). Seeds 2 to 6 were also returned by the queries and were removed as duplicates.
