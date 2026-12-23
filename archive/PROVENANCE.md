# Provenance

US Department of Energy, Alternative Fuels Data Center (AFDC), Vehicle Registration Counts by State. One page per year, downloaded on 23 December 2026 from `https://afdc.energy.gov/vehicle-registration?year=<year>` (User-Agent `DataHub (+https://datahub.io)`) by `scripts/build.py`. A saved page is replaced only when its counts change, because other parts of the page differ on every request. The workflow commits only `data/`.

robots.txt on afdc.energy.gov sets no rules. The page has no login, consent notice or terms box.

Source note on the page: "This page provides approximate light-duty vehicle registration counts derived by the National Laboratory of the Rockies with data from Experian Information Solutions. Counts are rounded to the closest 100 vehicles and reflect the total number of light-duty registered vehicles through the selected year." Neither this page, TransAtlas (https://afdc.energy.gov/transatlas) nor the AFDC disclaimer (https://afdc.energy.gov/disclaimer) reserves rights in the counts for Experian or limits reuse.

Terms: DOE web policies (https://www.energy.gov/web-policies, read 23 December 2026): "Government information at DOE websites is in the public domain. Public domain information may be freely distributed and copied, but it is requested that in any subsequent use the Department of Energy be given appropriate acknowledgement." The same policy warns that DOE sites may also carry material contributed or licensed by private companies that may be protected.

AFDC has separate click-to-agree terms on https://afdc.energy.gov/data_download. That form covers only fuelling stations, laws and incentives, and medium- and heavy-duty vehicles, not these counts. We did not use it. Its terms say the data "may be used for any purpose whatsoever".

Release dates, from monthly Internet Archive copies of the page: 2021 was there by 18 August 2022; 2022 appeared between 22 July and 15 August 2023; 2023 between 4 August and 17 September 2024; 2024 between 8 November 2025 and 15 January 2026; 2025 between 1 July and 1 August 2026. Archived 2023 copies of the 2020, 2021 and 2022 tables match the current ones (the 2021 table has since gained the unknown-fuel column).

| File | Bytes | sha256 |
|---|---|---|
| vehicle-registration-2016.html | 65,510 | e31404896c1ab6916e572a6e238d4a9f64807212a10631fb7cf8db915a60e5cd |
| vehicle-registration-2017.html | 65,532 | 53f46c46f3c9cb2fb3d6174027c4c1695f18e305da18e0adc7c5cf6320bd9c4e |
| vehicle-registration-2018.html | 65,570 | 44085c1e9f1cacd7e4fc6789288739ffb9fbfcaa3be5cf622c2ea458ab25978a |
| vehicle-registration-2019.html | 65,599 | 03cd717ceabd5915a19168dd17e570bc8ac6d52ffc92c6204e86eb6a4bc50ae4 |
| vehicle-registration-2020.html | 65,607 | 06fa6d8ec75faf8282e9e0a44450e7d5c43f8b49551b1b9344a8e8f414202ce1 |
| vehicle-registration-2021.html | 65,816 | 3be8fde5f8041f74e63499ae1bd50fcb945487d30d40a7eac8222721d289e4c1 |
| vehicle-registration-2022.html | 65,803 | 24a265ee7a3437d953a66a25b8b7a1a4b205083186ef599e6a429ca943f29368 |
| vehicle-registration-2023.html | 65,815 | 73c03e45290a7120cc9b05002304372ae876e4511d647828a1a7ff004a89aac0 |
| vehicle-registration-2024.html | 65,835 | 89c1ebb951a3523f428129623ed29e6868e584ec7f1df636e7112585b6649e2b |
| vehicle-registration-2025.html | 65,852 | b42fe6ca0dc87921b9fc5d07782771184d24c4a16b003ad860372e0a72d8af13 |
