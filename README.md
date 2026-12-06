> Independent analysis on public data by Sara Elshamy. Not affiliated with or endorsed by USAFacts or USAspending.gov.

# Which state gets the most federal money per person? Check where Medicare is booked first.

Independent analysis of public USAspending.gov data (API, FY2025: Oct 1 2024 - Sep 30 2025, all award types, by state). Not affiliated with USAFacts or any agency.

## What I found
1. A naive per-person ranking of federal award dollars by place of performance puts **North Dakota first, at about $126,000 per resident**. That is not plausible as money reaching North Dakotans.
2. Breaking the total down by award type, North Dakota's number is almost entirely **direct payments ($120k per person)**. The largest awards are Medicare Supplementary Medical Insurance (CFDA 93.774, Part B), listed as "MULTIPLE RECIPIENTS". Medicare claim payments appear to be recorded where they are processed (the Medicare contractor's location), not where beneficiaries live.
3. Medicare Parts A and B (93.773 + 93.774) are **$1.00 trillion, 19% of all award dollars**. **57% of it is booked in five states (MN, IN, PA, KY, ND) that hold 9.2% of the population.**
4. Removing Medicare A+B, **North Dakota falls from #1 to #19**, Indiana from #8 to #39 and South Carolina from #9 to #28. New York and Florida barely move.
5. The two location fields (recipient location vs. place of performance) agree closely overall (Spearman 0.986), but Colorado moves 11 places and Guam 6. That's worth a footnote whenever one of them is used.
6. **Open question:** the U.S. Virgin Islands still shows about $123k per person in grants after the Medicare correction, and its largest single grants are only about $0.1B each. I could not explain this in the time I had. My next checks would be the population value used and multi-year obligations (for example, disaster recovery).

## Why it matters
A per-person map of federal spending is a common way to answer "where does the money go?" The headline answer changes completely depending on whether national programs paid through regional processors are included. A careful version should exclude or reallocate them, using CMS enrollment by state, and say so in a footnote.

## Files
- `spending.py`: recipient vs. place-of-performance comparison (state_federal_awards_fy2025.csv)
- `by_award_type.py`: per-person dollars by award type (by_award_type_fy2025.csv)
- `top_awards.py`: largest direct-payment and grant awards in the outlier states
- `medicare_split.py`: rankings with and without Medicare A+B (state_awards_with_medicare_split_fy2025.csv)

Limitations: award amounts in the "top awards" listing are award totals, not FY2025 obligations only; population comes from the USAspending response; reallocating Medicare by enrollment is the natural next step and is not done here.

