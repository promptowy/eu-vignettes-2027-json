# European Motorway Vignettes & Road Tolls 2027 (Open JSON Dataset)

Open, machine-readable dataset of **official 2027 European motorway vignette prices, validity rules, major toll changes, and direct government operator shops (0% reseller markup)** - maintained by [TollTrail.com](https://tolltrail.com/).

## Key 2027 Changes Covered
- **Austria (AT):** Physical windscreen stickers phased out starting **1 January 2027** - all ASFINAG vignettes become 100% digital (1-day €9.80, 10-day €13.00, 2-month €32.60, annual €108.90).
- **Croatia (HR):** Barrier-free electronic tolling (**Crolibertas**) scheduled to launch **1 March 2027** (distance-based via license plate or ENC, no motorway vignette).
- **Czechia (CZ), Slovakia (SK), Slovenia (SI), Hungary (HU), Switzerland (CH):** Official 2027 state portal URLs and passenger-car (<=3.5t) tariffs without reseller markups.

## Interactive Tools & Free Embed Widget
- **2027 Vignette Comparison Table:** https://tolltrail.com/en/vignette-prices-2027/
- **Alps Ski Trip Toll Calculator 2027:** https://tolltrail.com/en/ski-trip-toll-calculator-2027/
- **Free `<iframe>` Embed Widget for Travel Blogs:** https://tolltrail.com/en/embed-vignette-calculator/

## Data Format (`vignettes-2027.json`)
```json
{
  "country": "AT",
  "operator": "ASFINAG",
  "official_shop": "https://shop.asfinag.at/",
  "currency": "EUR",
  "digital_only_from": "2027-01-01",
  "prices_2027": { "d1": 9.80, "d10": 13.00, "m2": 32.60, "year": 108.90 }
}
```

## License
MIT - free to use in travel apps, route planners, and blogs with attribution to [TollTrail.com](https://tolltrail.com/).
