-- knowledge_base=# EXPLAIN ANALYZE
-- knowledge_base-# SELECT *
-- knowledge_base-# FROM documents
-- knowledge_base-# WHERE user_id = 1;
--                                                QUERY PLAN                                                
-- ---------------------------------------------------------------------------------------------------------
--  Seq Scan on documents  (cost=0.00..12.00 rows=1 width=478) (actual time=0.013..0.015 rows=4.00 loops=1)
--    Filter: (user_id = 1)
--    Rows Removed by Filter: 16                                      
--    Buffers: shared hit=1                                           
--  Planning:                                                         
--    Buffers: shared hit=77                                          
--  Planning Time: 1.690 ms                                           
--  Execution Time: 0.065 ms                                          
-- (8 rows)                                                           


-- after indexing 
-- psql -U postgres -h localhost -p 5432 -d knowledge_base
-- Password for user postgres: 

-- psql (19.0)
-- WARNING: Console code page (437) differs from Windows code page (1252)
--          8-bit characters might not work correctly. See psql reference
--          page "Notes for Windows users" for details.
-- Type "help" for help.

-- knowledge_base=# EXPLAIN ANALYZE
-- knowledge_base-# SELECT *
-- knowledge_base-# FROM documents
-- knowledge_base-# WHERE user_id = 1;
--                                                QUERY PLAN                                               
-- --------------------------------------------------------------------------------------------------------
--  Seq Scan on documents  (cost=0.00..1.25 rows=1 width=478) (actual time=0.020..0.022 rows=4.00 loops=1)
--    Filter: (user_id = 1)
--    Rows Removed by Filter: 16                                      
--    Buffers: shared hit=1                                           
--  Planning:                                                         
--    Buffers: shared hit=100 read=2                                  
--  Planning Time: 3.936 ms                                           
--  Execution Time: 0.055 ms                                          
-- (8 rows)                                                           
                                                                   
          

-- =========================================
-- Knowledge Base Database Indexes
-- =========================================

-- Speed up searching documents by user
CREATE INDEX idx_documents_user_id
ON documents(user_id);

-- Speed up searching documents by category
CREATE INDEX idx_documents_category_id
ON documents(category_id);

-- Speed up searching document-tag relationships by tag
CREATE INDEX idx_document_tags_tag_id
ON document_tags(tag_id);
