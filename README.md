In 2003 the Pinot Noir harvest in Burgundy began on 19 August, the earliest in more than six centuries of records and eight days ahead of the previous record, set in 1523. From 1988 to 2003 the harvest came on average about nine days earlier than it had from 1370 to 1987. The series stops in 2003, so it does not show the hot summers since. This dataset gives the date the grape harvest began in Burgundy every year from 1370 to 2003, compiled from village and town records, with the April-August temperature that scientists reconstructed from it.

## What stands out

- **Harvest dates track summer heat**: the five earliest harvests, 2003, 1523, 1473, 1893 and 1420, are also the hottest summers in the reconstruction.
- **The latest harvest began on 27 October 1436.** The harvest of 1816, the "year without a summer" after the eruption of Tambora, began on 26 October.
- **For six centuries the harvest usually began in late September**, on average 27 days after 1 September.

## Data

- `data/harvest-dates.csv`: one row per year, 1370 to 2003: the start of the harvest as days after 1 September and as a calendar date (rounded to the nearest day, halves up), and the reconstructed April-August temperature in Dijon as a difference from the 1960-1989 average. 1978 has no harvest date.

The harvest date is the median of up to 18 Burgundy towns and villages each year, standardised to the record of Dijon, the longest series; it was compiled by the historian Emmanuel Le Roy Ladurie and extended to 2003. The temperatures are not measurements: they are estimated from the harvest dates with a model of Pinot Noir ripening, so the two columns are not independent evidence. Harvest dates also depend on choices by growers, such as the ripeness they wanted.

## Source and licence

Chuine, I., P. Yiou, N. Viovy, B. Seguin, V. Daux and E. Le Roy Ladurie (2004), "Grape ripening as a past climate indicator", *Nature* 432: 289-290. Data from the [NOAA NCEI paleoclimate archive](https://www.ncei.noaa.gov/pub/data/paleo/historical/france/burgundy2004.txt) (Data Contribution Series 2005-007, kept in `archive/`), which publishes it openly with no use restriction stated and asks for the original reference to be cited; this package is labelled CC BY 4.0 on that basis.

## Upkeep

Frozen snapshot of the 2004 series, built on 19 December 2026. A separate series for Beaune, rebuilt from the archives by Labbé et al. (2019), runs from 1354 to 2018 and is a candidate for a companion dataset.
