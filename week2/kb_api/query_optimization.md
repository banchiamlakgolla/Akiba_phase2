# Task 7: Django ORM Query Optimization

## Objective
To identify and solve the N+1 query problem using Django ORM optimization techniques.

## Implementation
Two document views were implemented:

1. **Unoptimized view:** Retrieves documents using the normal ORM query and accesses related authors, categories, and tags.
2. **Optimized view:** Uses `select_related()` for author and category relationships and `prefetch_related()` for tags.

## Performance Comparison

| Implementation | Number of Queries |
|---|---:|
| Unoptimized | 61 |
| Optimized | 2 |

## Optimization Techniques

- `select_related()`: Retrieves related ForeignKey objects through SQL JOINs.
- `prefetch_related()`: Retrieves ManyToMany relationships separately and combines the results in Python.

## Conclusion
The optimization reduced database queries from 61 to 2, representing approximately 96.7% fewer queries. This demonstrates how Django ORM optimization can reduce unnecessary database communication and improve application efficiency.