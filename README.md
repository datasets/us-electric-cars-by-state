California had half of all US electric cars in 2016. By the end of 2025 it had just under a third: 1.8 million out of 5.7 million. This dataset counts the electric cars, plug-in hybrids and all cars and light trucks registered in every US state and Washington, DC, each year from 2016 to 2025. It covers all registered vehicles, not just new sales.

## What stands out

- **California's share has fallen every year**, from 50% to 32%, though its own count grew 13-fold. In the rest of the country it grew 28-fold.
- **Only about one US car in 50 is electric.** That is 1.9%, up from 0.1% in 2016. Adding plug-in hybrids makes it 2.5%.
- **California is the most electric state, North Dakota the least.** In California 4.8% of cars are electric, in North Dakota 0.2%. Washington, DC comes second with 4.2%, then Washington state with 3.4%.
- **Georgia dropped from second to ninth.** It had 18,000 electric cars in 2016, more than any state but California. A year later it had 14,400.

## Data

- `data/electric-cars-by-state.csv`: electric cars, plug-in hybrids, all cars and light trucks, and shares, by state and year.
- `data/electric-cars-us.csv`: the same counts for the whole country.
- `data/vehicles-by-state-and-fuel.csv`: all 12 fuel groups, by state and year.

## Caveats

- **Electric means battery only.** Plug-in hybrids have their own column. "Cars" here includes SUVs, pickups and vans, but not heavy trucks or buses.
- **Counts are estimates, rounded to the nearest 100.** A zero can mean up to 50 cars, as in North Dakota in 2016. Fuel type comes from the vehicle identification number, so later conversions are missed.
- **Other fuels don't compare well over time.** The groups changed between 2020 and 2021: biodiesel appears, and flex fuel, diesel and natural gas drop. In 2025 hybrids jump from 8.5 to 13.9 million, more than sales are likely to explain. Electric cars show no such break that year.
- **A few state figures jump.** Louisiana's electric cars almost doubled in 2025, from 11,600 to 22,600, while no other state grew by more than half. Rhode Island's total for all cars fell 7% that year.

## Source and licence

US Department of Energy, Alternative Fuels Data Center, [Vehicle Registration Counts by State](https://afdc.energy.gov/vehicle-registration), retrieved 23 December 2026. The National Laboratory of the Rockies derived the counts with data from Experian Information Solutions. The department says government information on its websites is [in the public domain](https://www.energy.gov/web-policies) and asks for credit. DataHub added up the totals and calculated the shares.

Related: [electric cars in Norway](https://datahub.io/core/norway-electric-cars), where almost one car in three is electric, and [US car and truck sales](https://datahub.io/core/us-vehicle-sales).

## Upkeep

Updated annually, but slowly. Each year's figures have come about 7 to 12 months after it ended, on no fixed date: 2025's arrived in July 2026. Expect 2026's in the second half of 2027. A GitHub Actions job checks monthly and commits corrections; when a new year appears it stops until the page has been updated too. The figures quoted above and the state chart are for the end of 2025.
