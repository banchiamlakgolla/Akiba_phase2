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
