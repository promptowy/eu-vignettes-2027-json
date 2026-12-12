# European motorway vignettes and tolls for 2027

[Download the JSON snapshot](vignettes-2027.json) for Austria, Czechia, Slovakia, Slovenia, Hungary, Switzerland and Croatia. Each record links to a guide and a national toll portal. This independent dataset is maintained by [TollTrail](https://tolltrail.com/).

## Price coverage

Hungary uses the [national D1 tariff for 2027](https://nemzetiutdij.hu/hu/hirek/elerhetoek-a-2027-es-e-matrica-arak). Czech prices are omitted because the [operator's price list](https://edalnice.gov.cz/en/price-list) is dated January 2026.

Skip records marked unverified or with an empty prices object. Missing prices never mean free travel. Check the vehicle class, route and date before purchasing.

## Share a road trip bill offline

[Split receipts by currency](trip-split/README.md) with Python. Each expense has a payer and a passenger list. The output shows each person's share and balance in minor units. No exchange rate, tariff data or account is required.

[Example receipts](trip-split/example.csv) - [Expected balances](trip-split/expected.csv)

## Travel tools

- [Compare vignette prices](https://tolltrail.com/en/vignette-prices-europe-2027/)
- [Plan an Alpine ski trip](https://tolltrail.com/en/ski-trip-toll-calculator-2027/)
- [Embed the vignette calculator](https://tolltrail.com/en/embed-vignette-calculator/)

## License

[MIT](LICENSE).
