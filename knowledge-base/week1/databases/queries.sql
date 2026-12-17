
-- =========================================
-- Knowledge Base Analytical Queries
-- =========================================

-- 1. Count documents created by each user
SELECT
    u.username,
    COUNT(d.document_id) AS total_documents
FROM users u
LEFT JOIN documents d
    ON u.user_id = d.user_id
GROUP BY u.user_id, u.username
ORDER BY total_documents DESC;


-- 2. Count documents in each category
SELECT
    c.name AS category_name,
    COUNT(d.document_id) AS total_documents
FROM categories c
LEFT JOIN documents d
    ON c.category_id = d.category_id
GROUP BY c.category_id, c.name
ORDER BY total_documents DESC;


-- 3. Find users who have created more than 3 documents
SELECT
    u.username,
    COUNT(d.document_id) AS total_documents
FROM users u
JOIN documents d
    ON u.user_id = d.user_id
GROUP BY u.user_id, u.username
HAVING COUNT(d.document_id) > 3
ORDER BY total_documents DESC;


-- 4. Find the most popular tags based on document usage
SELECT
    t.name AS tag_name,
    COUNT(dt.document_id) AS usage_count
FROM tags t
LEFT JOIN document_tags dt
    ON t.tag_id = dt.tag_id
GROUP BY t.tag_id, t.name
ORDER BY usage_count DESC;



-- 5. Count distinct documents associated with each tag
SELECT
    t.name AS tag_name,
    COUNT(DISTINCT d.document_id) AS total_documents
FROM tags t
LEFT JOIN document_tags dt
    ON t.tag_id = dt.tag_id
LEFT JOIN documents d
    ON dt.document_id = d.document_id
GROUP BY t.tag_id, t.name
ORDER BY total_documents DESC, t.name;

