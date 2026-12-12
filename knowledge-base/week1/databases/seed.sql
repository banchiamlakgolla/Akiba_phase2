
-- =========================================
-- Knowledge Base Sample Data
-- =========================================

-- 1. Insert users
INSERT INTO users (username, email, password_hash) VALUES
('abebe', 'abebe@example.com', 'hash_abebe'),
('hana', 'hana@example.com', 'hash_hana'),
('dawit', 'dawit@example.com', 'hash_dawit'),
('selam', 'selam@example.com', 'hash_selam'),
('meron', 'meron@example.com', 'hash_meron');

-- 2. Insert categories
INSERT INTO categories (name, description) VALUES
('Account Management', 'User accounts and profile management'),
('Technical Support', 'Technical problems and troubleshooting'),
('Billing', 'Payments, invoices, and subscriptions'),
('Getting Started', 'Guides for new users'),
('Security', 'Account security and protection');

-- 3. Insert tags
INSERT INTO tags (name) VALUES
('password'),
('login'),
('security'),
('payment'),
('invoice'),
('account'),
('troubleshooting'),
('tutorial'),
('subscription'),
('profile');

-- 4. Insert documents
INSERT INTO documents (title, content, user_id, category_id) VALUES
('How to Reset Your Password', 'Steps to reset a forgotten password.', 1, 1),
('How to Change Your Username', 'Instructions for changing your username.', 2, 1),
('How to Update Your Email', 'Steps to update your registered email.', 3, 1),
('Creating a New Account', 'Guide to creating a new account.', 4, 4),
('How to Delete Your Account', 'Instructions for deleting an account.', 5, 1),

('Troubleshooting Login Problems', 'Solutions for common login issues.', 1, 2),
('Fixing Connection Errors', 'Steps to resolve connection errors.', 2, 2),
('Browser Compatibility Guide', 'Supported browsers and settings.', 3, 2),
('Solving Application Errors', 'Common application errors and solutions.', 4, 2),
('Contacting Technical Support', 'How to contact technical support.', 5, 2),

('How to Make a Payment', 'Instructions for completing a payment.', 1, 3),
('Understanding Your Invoice', 'Explanation of invoice details.', 2, 3),
('Payment Methods', 'Available payment methods.', 3, 3),
('Subscription Plans', 'Overview of available subscription plans.', 4, 3),
('How to Cancel a Subscription', 'Steps to cancel a subscription.', 5, 3),

('Getting Started Guide', 'Introduction to the knowledge base.', 1, 4),
('Navigating the Dashboard', 'How to use the dashboard.', 2, 4),
('Creating Your First Document', 'Instructions for creating a document.', 3, 4),

('Protecting Your Account', 'Tips for keeping your account secure.', 4, 5),
('Recognizing Security Threats', 'How to recognize common security threats.', 5, 5);

-- 5. Insert document-tag relationships
INSERT INTO document_tags (document_id, tag_id) VALUES
(1, 1), (1, 3), (1, 6),
(2, 6), (2, 10),
(3, 6), (3, 10),
(4, 6), (4, 8),
(5, 6), (5, 3),
(6, 1), (6, 2), (6, 7),
(7, 7),
(8, 7), (8, 8),
(9, 7),
(10, 7),
(11, 4), (11, 5),
(12, 5),
(13, 4),
(14, 9),
(15, 9),
(16, 8),
(17, 8),
(18, 8),
(19, 3), (19, 6),
(20, 3);
