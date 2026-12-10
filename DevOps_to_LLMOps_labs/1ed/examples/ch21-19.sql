CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE lab_chunks (
  id text PRIMARY KEY, team text NOT NULL,
  embedding vector(3) NOT NULL
);
INSERT INTO lab_chunks VALUES
 ('a','ops','[1,0,0]'),
 ('b','ops','[0.8,0.2,0]'),
 ('c','other','[0,1,0]');
SELECT id, embedding <=> '[1,0,0]' AS distance
FROM lab_chunks WHERE team = 'ops'
ORDER BY embedding <=> '[1,0,0]' LIMIT 2;
CREATE INDEX ON lab_chunks USING hnsw
 (embedding vector_cosine_ops);
EXPLAIN (ANALYZE, BUFFERS)
SELECT id FROM lab_chunks WHERE team = 'ops'
ORDER BY embedding <=> '[1,0,0]' LIMIT 2;
