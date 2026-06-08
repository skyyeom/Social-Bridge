# SocialBridge Architecture Notes

SocialBridge separates user understanding, memory, retrieval, generation, and evaluation into independent modules so that each component can be replaced or evaluated separately. The current prototype uses lightweight deterministic classifiers for reproducibility. The intended research extension is to replace these modules with trained neural classifiers and compare the full system against ablated baselines.
