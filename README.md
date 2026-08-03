# homeassistant-heizoelpreis

Add the code in heizoelpreis.yaml to your configuration.yaml.  

In `heizoelpreis.yaml`:
- set `app` to `"de"` for Germany or `"ch"` for Switzerland
- replace `zip_code` with your zip code / Postleitzahl
- replace `amount` with your amount of heating oil (minimum is 500, I believe)
- replace `stations` with your unloading points

For Switzerland (`app: "ch"`), the URL uses:
`https://www.heizoel24.ch/heizoel/angebotsliste?...`

For Germany (`app: "de"`), the URL uses:
`https://www.heizoel24.de/DailyPriceXml.ashx?...`

Scan interval is 3600 for once an hour.  
You can add a chart on your dashboard (i use apexchart-card for long term), sensor is sensor.heizoelpreis 

[<img src='./apexchart.png'>](./apexchart.png)
