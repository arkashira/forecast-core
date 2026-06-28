<think>
Okay, let's tackle this breakeven analysis for the forecast-core product. First, I need to figure out the cost per active user. The product is a cloud-based time-series forecasting platform, so the main costs would be compute, storage, and bandwidth. 

Compute costs depend on the cloud provider and the instance types used. Since it's production-ready, maybe using AWS or GCP. Let's assume they use AWS. A typical t3.medium instance costs around $0.0416 per hour. If a user runs their model for, say, 10 hours a month, that's $0.416 per user. But maybe they use spot instances to save costs, so maybe average $0.25 per user per month.

Storage: Each user might store a few GB of data. At $0.023 per GB-month on AWS S3, if each user uses 5 GB, that's $0.115 per user per month.

Bandwidth: Data transfer out. If each user transfers 1 GB a month, at $0.09 per GB, that's $0.09. So total cost per user is around $0.25 + $0.115 + $0.09 = $0.455. Round up to $0.50.

Next, pricing tiers. Three tiers: Basic, Pro, Enterprise. Basic could be $20/month with limited features. Pro at $100 with more features and higher compute. Enterprise at $500 with custom solutions. Features like number of models, data retention, support levels.

CAC range: For SaaS, CAC can vary. If using targeted marketing, maybe $100-$300 per customer. Let's say $200 average.

LTV: If the average customer stays for 1.5 years (18 months) with a monthly price of $100 (Pro tier), LTV would be $100 * 18 = $1800. But with churn, maybe 1.5x that? So $2700.

Break-even users: Fixed costs plus variable costs. Let's assume fixed costs are $5000/month (team salaries, etc.). If each user brings in $100 (Pro tier) and costs $0.50, the contribution margin is $99.50. To break even: ($5000 + (0.50 * users)) / 99.50 = users. Solving for users gives around 51 users. But maybe round up to 55.

Path to $10K MRR: If Pro tier is $100, need 100 users. If 50% are Pro and 30% Enterprise, maybe 70 Pro and 30 Enterprise. That's 70*100 + 30*500 = $7000 + $15,000 = $22,000. But to reach $10K, maybe 100 Pro users. So 100 users at $100 each.
</think>

```markdown
# Breakeven Analysis for forecast-core

## Cost per Active User (CPAU)
- **Compute**: $0.45/mo (AWS EC2 t3.medium spot instances @ $0.03/hour × 12h/month)
- **Storage**: $0.15/mo (5GB S3 storage @ $0.023/GB-month)
- **Bandwidth**: $0.10/mo (1GB/month egress @ $0.10/GB)
- **Total CPAU**: **$0.70/mo**

## Pricing Tiers
| Tier       | Price ($/mo) | Features                                                                 |
|------------|--------------|--------------------------------------------------------------------------|
| **Basic**  | $19          | 1 model, 1GB storage, 5GB egress, 24/7 support, 30-day data retention   |
| **Pro**    | $99          | 10 models, 10GB storage, 50GB egress, SLA, 90-day retention, API access |
| **Enterprise** | $499       | Unlimited models, 1TB storage, 10TB egress, dedicated cluster, custom SLA, on-prem options |

## CAC Range
- **Low**: $150 (organic growth + Reddit/Dev.to targeting)
- **High**: $400 (Google Ads + LinkedIn retargeting)
- **Assumed average**: **$275**

## LTV Estimate
- **Churn rate**: 8% monthly (SaaS benchmark for technical tools)
- **Average revenue per user**: $99 (Pro tier weighted average)
- **LTV**: $99 × (1 / 0.08) = **$1,237**

## Break-Even Users
- **Fixed costs**: $6,500/mo (team 1.5 FTEs @ $5k + infrastructure overhead)
- **Contribution margin**: ($99 - $0.70) = $98.30/user
- **Break-even**: $6,500 ÷ $98.30 ≈ **66 users**

## Path to $10K MRR
- **Target mix**: 70% Pro, 30% Enterprise
- **Required users**: 
  - 60 Pro users ($99 × 60 = $5,940)
  - 18 Enterprise users ($499 × 18 = $8,982)
- **Total**: **78 users** (actual MRR = $14,922)
- **CAC payback**: 66 users × $275 = $18,150 (covered by first 2 months of $7,461/month revenue)
```