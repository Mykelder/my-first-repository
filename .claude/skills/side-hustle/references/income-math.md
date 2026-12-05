# Income maths

Work backwards from the target. Always show the working.

## Steps
1. Target net monthly income (after tax) the hustle must replace.
2. Gross needed: for a sole trader there is no employer super, no leave, no sick pay, and tax is not withheld. Run `python3 scripts/income_target.py --net 6500`. It gives gross annual revenue needed before business expenses, using resident tax rates plus Medicare levy.
3. Add a buffer for dead time: unpaid admin, sales, gaps between clients. Assume only 50 to 65 percent of working hours are billable in the first year.
4. Customers needed = gross monthly revenue / average monthly revenue per customer.
5. Outreach needed = customers / conversion rates. Warm outreach to a booked call is roughly 20 to 40 percent, call to paid is roughly 20 to 35 percent (estimates; replace with actuals after 20 conversations). So one customer is roughly 10 to 25 warm messages.
6. Hours check: customers x hours per customer per month must fit the available hours with sales time included. If not, the price is too low or the offer is wrong.

## Rules of thumb
- Retainers ($1,500 to $5,000 a month) get to a salary with 3 to 5 customers. Project work needs a pipeline every month. Hourly needs 100 to 150 billable hours a month.
- Effective hourly rate must clear the user's salary hourly rate by at least 1.5x, because of unpaid time and no leave.
- GST: registration is compulsory at $75,000 turnover. Price excluding GST in quotes and say so.
- Keep 25 to 30 percent of every payment aside for tax until an accountant says otherwise.
- Do not count the asset bet in the salary maths. Treat it as zero until it pays.

Rates are resident rates and change by year. The script prints the rate table it used; confirm with an accountant before relying on it.
