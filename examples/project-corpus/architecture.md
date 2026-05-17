# Architecture Notes

The pipeline has five stages: loader, chunker, scorer, composer, and provider adapter. The provider adapter is optional for the local MVP but will later call MiMo V2.5 for long-context reranking and synthesis.

The output must include citations so an agent can verify claims before writing code or making plans.
