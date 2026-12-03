# Colour mappings

Every shipped mapping in all four editions, with the vanilla value it replaces. Europa Universalis V rewrites 90 tags across 27 complete regional files under `in_game/setup/countries/` (`out/eu5/`); Hearts of Iron IV rewrites 143 entries across `common/countries/colors.txt` and 41 per-country files (`out/hoi4/`); Imperator: Rome rewrites 67 per-country files under `setup/countries/` (`out/imperator/`); Victoria 3 renders 164 `INJECT:` blocks into `common/country_definitions/sc_country_colours.txt` (inside `out/vic3/`), alphabetical by tag.

## Column reference

| Column | Meaning |
|--------|---------|
| Tag | The three-character country key the entry writes into |
| Country | The vanilla localised name, as recorded in the file comment |
| Palette entry | The palette row name, shown only when it differs from the country name |
| New colour | The value the build emits |
| Vanilla colour | The value it replaces, converted to `#RRGGBB` from whatever syntax vanilla used |
| Source | The palette attribution |
| Lifecycle | Victoria 3 only: `start` = exists at the 1836 start; `formable` = a country-formation target; `release only` = neither |
| Output file | Hearts of Iron IV and Imperator: Rome: the vanilla file the edition rewrites |

The four editions reach a country differently. Europa Universalis V reads whole regional files under `in_game/setup/countries/`, so each mapped region is copied and only its mapped `color` keys are rewritten. Hearts of Iron IV reads `common/countries/colors.txt`, so a mapped tag present there is rewritten in place, and a tag absent from it is rewritten in its own `common/countries/<name>.txt`. Imperator: Rome reads one `setup/countries/<group>/<tag>.txt` per country, so every mapping rewrites that file. Victoria 3 accepts one `INJECT:<tag>` block per country in a single file.

## Coverage

| Edition | Country keys in vanilla | Shipped tags | Palette rows used |
|---------|-------------------------|--------------|-------------------|
| Europa Universalis V | 2,353 definitions | 90 | 90 |
| Hearts of Iron IV | 364 tags | 143 | 133 |
| Imperator: Rome | 598 tags | 67 | 67 |
| Victoria 3 | 835 definitions | 164 | 162 |

The shipped count exceeds the palette rows used because a handful of rows cover more than one tag: Hearts of Iron IV's Spain (`SPA`, `SPB`, `SPC`, `SPD`, `SPR`), China (`CHI`, `MAN`, `PRC`, `RNG`), Germany (`DDR`, `GER`, `WGR`), and Syria (`ASY`, `SYR`); Victoria 3's India (`BHT`, `HND`) and Romania (`ROM`, `WAL`).

The link between a palette row and a tag is made by identity, not by spelling. Hearts of Iron IV localises `ENG` as "Britain" and `USA` as "America"; Imperator localises `ICE` as "Icenia", `AXM` as "Aksum", `DLM` as "Delmatia", `NBT` as "Nabatea", and `RHO` as "Rhodes". Victoria 3 maps `CNW` to the palette row `Cornwall`, whose alias is the historical Dumnonia. Each of those links is recorded in the tables below, where the Country column shows the vanilla name.

## Victoria 3

Lifecycle distribution: 63 start-only, 32 formable-only, 11 both, 57 neither.

| Tag | Country | Palette entry | New colour | Vanilla colour | Source | Lifecycle |
|---|---|---|---|---|---|---|
| `ABK` | Abkhazia | — | `#00993E` | `#5CBC49` | Official flag | start |
| `AFG` | Afghanistan | — | `#A37939` | `#5C9498` | Crusader Kings 2 | formable |
| `ALB` | Albania | — | `#AC2E26` | `#B5486A` | eRepublik (Old UI) | release only |
| `ALD` | Algeria | — | `#006633` | `#DCCA60` | Official flag | formable |
| `ALI` | Altai | — | `#FFFFFF` | `#4A79C6` | Official flag | release only |
| `ALK` | Alaska | — | `#0F204B` | `#F9FBFF` | Official flag | start |
| `ANL` | Andalusia | — | `#1F8A28` | `#F0E69B` | Crusader Kings 2 | release only |
| `AOT` | Aotearoa | Maori | `#CA1415` | `#2F8CBF` | Civilization 6 | formable |
| `APC` | Apache | — | `#C49B6F` | `#C69E6D` | Total War: Medieval 2 - Kingdoms | start |
| `ARA` | Arabia | — | `#2B582E` | `#426F13` | Civilization 5 (Arabia) | formable |
| `ARG` | Argentina | — | `#74ACDF` | `#6566A3` | Official flag | start |
| `ARM` | Armenia | — | `#207355` | `#803F80` | Total War: Rome | release only |
| `ARN` | Aragon | — | `#A66216` | `#A64448` | Crusader Kings 2 | release only |
| `AST` | Australia | — | `#156C30` | `#4D8B6A` | Civilization 6 | formable |
| `ASU` | Asturias | — | `#0066FF` | `#68ADE6` | Official flag | release only |
| `AUS` | Austria | — | `#FFFFFF` | `#D3DCF0` | Official flag | start |
| `AWS` | Aussa | Afar | `#990033` | `#7D7D64` | Hearts of Iron 4 | start |
| `AZB` | Azerbaijan | — | `#509E2F` | `#AC3820` | Official flag | release only |
| `BAD` | Baden | — | `#E2001A` | `#76E5D7` | Official flag | start |
| `BAH` | Bahamas | — | `#00778B` | `#00778C` | Official flag | release only |
| `BAV` | Bavaria | — | `#0098D4` | `#79AFEB` | Official flag | start |
| `BEL` | Belgium | — | `#7D9A40` | `#EBC87F` | eRepublik (Old UI) | start |
| `BEN` | Benin | — | `#008751` | `#6EAD81` | Official flag | start |
| `BHT` | India | — | `#128807` | `#68447C` | Civilization 5 | formable |
| `BHU` | Bhutan | — | `#FFCD00` | `#5DB44C` | Official flag | start |
| `BOH` | Bohemia | Czechia | `#00ab93` | `#A18B28` | Age of Empires II HD (Teal) | release only |
| `BOL` | Bolivia | — | `#F0E53C` | `#DBB6B6` | Official flag | start |
| `BOS` | Bosnia-Herzegovina | Bosnia | `#002395` | `#F0A782` | Official flag | release only |
| `BRD` | Burundi | — | `#C8102E` | `#15BF10` | Official flag | start |
| `BRI` | Brittany | — | `#FFFFFF` | `#D7C3E1` | Official flag | release only |
| `BRU` | Brunei | — | `#F7E017` | `#2959AE` | Official flag | start |
| `BRY` | Buryatia | — | `#0039A6` | `#323278` | Official flag | release only |
| `BRZ` | Brazil | — | `#009440` | `#279C54` | Official flag | both |
| `BUG` | Buganda | — | `#003CC8` | `#1515E3` | Official flag | start |
| `BUL` | Bulgaria | — | `#715865` | `#746B8C` | Crusader Kings 2 | release only |
| `BUR` | Burma | Myanmar | `#34B233` | `#6DA87F` | Official Flag | start |
| `BYE` | Belarus | — | `#CE1720` | `#ACAAAA` | Official flag | release only |
| `BYZ` | Byzantium | Eastern Roman Empire | `#460076` | `#9352AD` | Civilization 5 (Rome) | formable |
| `CAL` | California | — | `#FFFFFF` | `#90B56A` | Official flag | release only |
| `CAM` | Cambodia | — | `#E00025` | `#7FB43C` | Official flag | start |
| `CAN` | Canada | — | `#D52B1E` | `#71353F` | Official flag | formable |
| `CNW` | Cornwall | — | `#943515` | `#C25E3F` | Total War: Rome II | formable |
| `CAS` | Castile | Castille | `#F3D117` | `#C7B342` | Crusader Kings 2 | release only |
| `CEY` | Sri Lanka | — | `#8D153A` | `#9C2F2F` | Official flag | release only |
| `CHC` | Chechnya | — | `#227733` | `#233430` | Official flag | start |
| `CHI` | China | — | `#EE1C25` | `#FCB93D` | Official flag (PRC) | both |
| `CHL` | Chile | — | `#ECFFAE` | `#EC9F59` | eRepublik (Old UI) | start |
| `CIR` | Circassia | Adygea | `#296912` | `#4B6037` | Official flag | start |
| `CLM` | Colombia | — | `#012A6C` | `#FFEAA8` | Civilization 6  (Gran Colombia) | both |
| `COR` | Corsica | — | `#000000` | `#44F2EC` | Official flag | release only |
| `CRI` | Crimea | — | `#00A3DD` | `#C8CA55` | Official flag (Crimean Tatar People) | release only |
| `CRO` | Croatia | — | `#867ACC` | `#FF7EF2` | eRepublik (Old UI) | start |
| `CSC` | Cascadia | — | `#275F2F` | `#699849` | Official flag | release only |
| `CYP` | Cyprus | — | `#F6D27C` | `#4E4B27` | Total War: Rome II | release only |
| `CYR` | Cyrenaica | — | `#22ABE6` | `#1E3750` | Imperator: Rome | release only |
| `DEN` | Denmark | — | `#C8102E` | `#802019` | Official flag | start |
| `ECU` | Ecuador | — | `#FFDD00` | `#2B8DAC` | Official flag | start |
| `EGY` | Egypt | — | `#FFFF2B` | `#FFCD9B` | Civilization 4 | start |
| `ELS` | El Salvador | — | `#0047AB` | `#002F5E` | Official flag | release only |
| `ENG` | England | — | `#6D0200` | `#B4633A` | Civilization 5 | formable |
| `EST` | Estonia | — | `#0072CE` | `#638999` | Official flag | release only |
| `ETH` | Ethiopia | — | `#02280F` | `#3878BF` | Civilization 5 | formable |
| `FIN` | Finland | — | `#FFFFFF` | `#CDD4E4` | Official flag | start |
| `FLA` | Flanders | — | `#FEEA28` | `#2B8DAC` | Official flag | release only |
| `FRA` | France | — | `#000099` | `#1432D2` | Official flag (Capet) | both |
| `GAL` | Galicia-Lodomeria | Galicia-Volhynia | `#329682` | `#0D5182` | Crusader Kings 2 | formable |
| `GEO` | Georgia | — | `#F9F9F9` | `#D22D2D` | Civilization 6 | formable |
| `GER` | Germany | — | `#B3B2B8` | `#93826E` | Civilization 5 | formable |
| `GRE` | Greece | — | `#0D5EAF` | `#7AB4D2` | Official flag | start |
| `GRN` | Greenland | — | `#FFFFFF` | `#1B852C` | Official flag | release only |
| `GUA` | Guatemala | — | `#4997D0` | `#73C2FB` | Official flag | release only |
| `HAI` | Haiti | — | `#00209F` | `#8BB3CF` | Official flag | start |
| `HND` | India | — | `#128807` | `#964DF0` | Civilization 5 | release only |
| `HRE` | Central Europe | Holy Roman Empire | `#000000` | `#FAFAF5` | Total War: Medieval 2 | formable |
| `HUN` | Hungary | — | `#EA5946` | `#98555C` | Total War: Medieval 2 | start |
| `IDN` | Indonesia | — | `#6FD3DA` | `#008080` | Civilization 5 | formable |
| `IRE` | Ireland | — | `#00340A` | `#709669` | Total War: Medieval 2 - Kingdoms | formable |
| `IRO` | Haudenosaunee | Iroquois | `#415757` | `#57B650` | Civilization 5 | release only |
| `IRQ` | Iraq | — | `#2D7639` | `#7A846E` | Crusader Kings 2 | release only |
| `ISR` | Israel | — | `#FFFFFF` | `#96D4D6` | Israel | release only |
| `ITA` | Italy | — | `#587D2D` | `#7DAB54` | eRepublik (Old UI) | formable |
| `JAM` | Jamaica | — | `#007749` | `#32540B` | Official flag | release only |
| `JAP` | Japan | — | `#FFFFFF` | `#C2353C` | Civilization 5 | start |
| `JUN` | Junagadh | — | `#01411C` | `#C8E5ED` | Official flag | start |
| `KAZ` | Kazakhstan | — | `#00ABC2` | `#6E96BE` | Official flag | formable |
| `KLM` | Kalmykia | — | `#FFC72C` | `#EEDC59` | Official flag | release only |
| `KON` | Kongo | — | `#F7D801` | `#C7A08B` | Civilization 6 | start |
| `KOR` | Korea | South Korea | `#0047A0` | `#9D9061` | Official flag | start |
| `KUK` | Danubian State | Carpathia | `#D27323` | `#BE5A5F` | Crusader Kings 2 | formable |
| `KUR` | Kurdistan | — | `#EAB31E` | `#C0F547` | Hearts of Iron 4 | release only |
| `KYR` | Kirgizia | Kyrgyzstan | `#FF0000` | `#A15757` | Official flag | formable |
| `LAT` | Latvia | — | `#9D2235` | `#6D1D50` | Official flag | release only |
| `LBY` | Libya | — | `#AA4A3C` | `#528976` | Total War: Rome II | formable |
| `LEO` | León | Leon | `#FD9E33` | `#630E57` | Crusader Kings 2 | release only |
| `LIP` | Lippe | Lipetsk | `#008E1F` | `#CB3EB9` | Official flag | start |
| `LIT` | Lithuania | — | `#0C1EC8` | `#9A4574` | Total War: Medieval 2 - Kingdoms | release only |
| `LOM` | Lombardia | Lombardy | `#C017D9` | `#926C92` | Total War: Rome - Barbarian Invasion | release only |
| `LOU` | Louisiana | — | `#01447B` | `#353490` | Official flag | release only |
| `LUX` | Luxembourg | — | `#00A3E0` | `#358C49` | Official flag | start |
| `MAD` | Madagascar | — | `#F9423A` | `#759678` | Official flag | start |
| `MAL` | Mali | — | `#780001` | `#4BB31B` | Civilization 6 | formable |
| `MAY` | Maya | — | `#009605` | `#62588E` | Total War: Medieval 2 - Kingdoms | release only |
| `MEX` | Mexico | — | `#006847` | `#388F35` | Official flag | both |
| `MGB` | Maghreb | — | `#FE7800` | `#D13F2C` | Total War: Medieval 2 (Moors) | formable |
| `MGL` | Mongolia | — | `#F4E7AA` | `#FFE07C` | Total War: Medieval 2 | release only |
| `MOL` | Moldavia | Moldova | `#B00000` | `#889D17` | Official flag (principality) | start |
| `MON` | Montenegro | — | `#CAA030` | `#276C8C` | eRepublik (Old UI) | start |
| `MOR` | Morocco | — | `#910200` | `#E09271` | Civilization 5 | start |
| `NAV` | Navarra | — | `#967805` | `#FCE93A` | Crusader Kings 2 | release only |
| `NBS` | New Brunswick | — | `#FFCD00` | `#EBC480` | Official flag | start |
| `NEP` | Nepal | — | `#E52320` | `#89B77C` | Official flag (1856-1930) | start |
| `NET` | Netherlands | — | `#FF9000` | `#CC5F29` | Civilization 5 | start |
| `NIC` | Nicaragua | — | `#0067C6` | `#2258BA` | Official flag | release only |
| `NOR` | Norway | — | `#80241A` | `#75A5BC` | Total War: Medieval 2 - Kingdoms | both |
| `NZL` | New Zealand | — | `#012169` | `#5AFA7F` | Official flag | release only |
| `PAK` | Pakistan | — | `#01411C` | `#A49D60` | Official flag | formable |
| `PAP` | Rome | — | `#8E001C` | `#D3DCB2` | Official flag | start |
| `PAT` | Mapuche | — | `#004FCE` | `#C4190A` | Civilization 6 | start |
| `PER` | Persia | — | `#12CCF5` | `#3C96E6` | Civilization 4 | start |
| `PEU` | Peru | — | `#D91023` | `#7C8CA2` | Official flag | formable |
| `PNS` | Polynesia | — | `#D95900` | `#F48C1E` | Civilization 5 | formable |
| `POL` | Poland | — | `#780001` | `#C55C6A` | Civilization 6 | both |
| `POR` | Portugal | — | `#006035` | `#1C5294` | Official flag | start |
| `PRG` | Paraguay | — | `#241265` | `#B12C1D` | eRepublik (Old UI) | start |
| `PRM` | Perm | — | `#CCBC7F` | `#EC9F5A` | Crusader Kings 2 | release only |
| `QUE` | Quebec | — | `#003DA5` | `#C28C56` | Official flag | start |
| `RAJ` | Rajputana | Rajastan | `#FF6400` | `#310D16` | Crusader Kings 2 | formable |
| `ROM` | Romania | — | `#FCD116` | `#1560B2` | Official flag | formable |
| `RUS` | Russia | — | `#EFB400` | `#2F5B12` | Civilization 5 | both |
| `SAF` | South Africa | — | `#994D99` | `#B49E7F` | eRepublik (Old UI) | start |
| `SAH` | Sahrawi | Sahara | `#C4B02E` | `#DCCA60` | Crusader Kings 2 - Historical Immersion Project | start |
| `SAR` | Sardinia-Piedmont | Sardinia | `#D2A5FF` | `#7592A7` | Crusader Kings 2 | start |
| `SAV` | Savoy | — | `#CC0000` | `#EBC4E7` | Official flag | release only |
| `SAX` | Saxony | — | `#000000` | `#9B93B4` | Total War: Medieval 2 | start |
| `SCA` | Scandinavia | — | `#3E7ABD` | `#3E7ABD` | Crusader Kings 2 | formable |
| `SCO` | Scotland | — | `#00105E` | `#C7AF0C` | Total War: Medieval 2 | release only |
| `SER` | Serbia | — | `#C6363C` | `#A64839` | Official flag | start |
| `SIA` | Siam | — | `#F5E637` | `#5889AC` | Civilization 5 | start |
| `SIC` | Two Sicilies | Sicily | `#464646` | `#49984C` | Total War: Medieval 2 | start |
| `SIL` | Sierra Leone | — | `#1EB53A` | `#7BCE65` | Official flag | start |
| `SLO` | Slovenia | — | `#7DB1C6` | `#415B7E` | eRepublik (Old UI) | release only |
| `SPA` | Spain | — | `#FABD00` | `#D48806` | Official flag | both |
| `SWE` | Sweden | — | `#005293` | `#5782C7` | Official flag | both |
| `SWI` | Switzerland | — | `#DA291C` | `#A52D26` | Official flag | start |
| `SWZ` | Swaziland | Eswatini | `#B10C0C` | `#FFD900` | Official flag | start |
| `SYR` | Syria | — | `#FFF4AE` | `#F1F5F0` | Civilization 5 (Assyria) | release only |
| `TAR` | Tatarstan | Tartaria | `#D3B150` | `#1FDAE5` | Crusader Kings 2 | release only |
| `TRC` | Turkmenistan | — | `#00843D` | `#A575D0` | Official flag | release only |
| `TRH` | Turkestan | — | `#CC9615` | `#D50027` | Crusader Kings 2 | formable |
| `TRS` | Transylvania | — | `#1B4B8B` | `#D3CFAD` | Official flag | start |
| `TUR` | Turkey | — | `#237806` | `#AACEA2` | Total War: Medieval 2 | start |
| `TUS` | Tuscany | — | `#FFFFFF` | `#546088` | Official flag | start |
| `UKR` | Ukraine | — | `#0057B7` | `#3E5AF0` | Official flag | release only |
| `USA` | America | United States | `#1F3378` | `#425EC1` | Civilization 5 | both |
| `UZB` | Uzbekistan | — | `#008BAF` | `#C7C7AA` | Official flag | formable |
| `VEN` | Venice | — | `#790303` | `#B40C01` | Total War: Medieval 2 | release only |
| `VGE` | Volga Germany | — | `#999999` | `—` | Hearts of Iron 4 | release only |
| `VNZ` | Venezuela | — | `#CB7BD2` | `#FFB08C` | eRepublik (Old UI) | start |
| `WAL` | Wallachia | Romania | `#FCD116` | `#A17E80` | Official flag | start |
| `WLL` | Wallonia | — | `#FFD100` | `#838D8E` | Official flag | release only |
| `WLS` | Wales | — | `#2BA224` | `#797E94` | Total War: Medieval 2 - Kingdoms | release only |
| `YUG` | Yugoslavia | — | `#48497E` | `#323C64` | Hearts of Iron 4 | formable |
| `YUN` | Yunnan | — | `#729450` | `#F5F5DC` | Hearts of Iron 4 | release only |
| `ZUL` | Zulu | — | `#783D02` | `#CCBAC9` | Civilization 6 | start |

`SCA` is the only mapping whose value equals vanilla exactly (`#3E7ABD`), shipped so the provenance is recorded. `BHT` and `HND` share the palette's India row; `ROM` and `WAL` share Romania's. Eight entries replace a non-RGB vanilla syntax: `BAH`, `BRZ`, `CAS`, `CEY`, `GRN`, `NET`, and `SPA` replace `hsv360` blocks, and `DEN` replaces an `hsv` block.

## Hearts of Iron IV

| Tag | Country | Palette entry | New colour | Vanilla colour | Source | Output file |
|---|---|---|---|---|---|---|
| `ABK` | Abkhazia | — | `#00993E` | `#33CC33` | Official flag | `colors.txt` |
| `ADU` | Andalusia | — | `#1F8A28` | `#F0E69B` | Crusader Kings 2 | `Andalusia.txt` |
| `AFA` | Afar | — | `#990033` | `#990033` | Hearts of Iron 4 | `colors.txt` |
| `AFG` | Afghanistan | — | `#A37939` | `#40A0A7` | Crusader Kings 2 | `colors.txt` |
| `ALB` | Albania | — | `#AC2E26` | `#952D66` | eRepublik (Old UI) | `colors.txt` |
| `ALG` | Algeria | — | `#006633` | `#996633` | Official flag | `Algeria.txt` |
| `ANG` | Angola | — | `#CC092F` | `#258C3D` | Official flag | `colors.txt` |
| `ARG` | Argentina | — | `#74ACDF` | `#919DEC` | Official flag | `colors.txt` |
| `ARM` | Armenia | — | `#207355` | `#B066B4` | Total War: Rome | `colors.txt` |
| `AST` | Australia | — | `#156C30` | `#398F61` | Civilization 6 | `colors.txt` |
| `ASY` | Assyria | Syria | `#FFF4AE` | `#800060` | Civilization 5 (Assyria) | `colors.txt` |
| `AUS` | Austria | — | `#FFFFFF` | `#C2C6D7` | Official flag | `colors.txt` |
| `AZR` | Azerbaijan | — | `#509E2F` | `#459731` | Official flag | `colors.txt` |
| `BAH` | Bahamas | — | `#00778B` | `#CCFFCC` | Official flag | `Bahamas.txt` |
| `BAN` | Bangladesh | — | `#006747` | `#CCCC00` | Official flag | `Bangladesh.txt` |
| `BAY` | Bavaria | — | `#0098D4` | `#E9E7F6` | Official flag | `colors.txt` |
| `BEL` | Belgium | — | `#7D9A40` | `#C1AB08` | eRepublik (Old UI) | `colors.txt` |
| `BHU` | Bhutan | — | `#FFCD00` | `#AC7A58` | Official flag | `colors.txt` |
| `BLR` | Belarus | — | `#CE1720` | `#B4DCBE` | Official flag | `colors.txt` |
| `BLZ` | Belize | — | `#171696` | `#00CCCC` | Official flag | `Belize.txt` |
| `BOL` | Bolivia | — | `#F0E53C` | `#CCA66C` | Official flag | `colors.txt` |
| `BOS` | Bosnia | — | `#002395` | `#CC6600` | Official flag | `Bosnia.txt` |
| `BOT` | Botswana | — | `#6DA9D2` | `#0B8470` | Official flag | `colors.txt` |
| `BRA` | Brazil | — | `#009440` | `#4C913F` | Official flag | `colors.txt` |
| `BRD` | Burundi | — | `#C8102E` | `#CC9900` | Official flag | `Burundi.txt` |
| `BRI` | Brittany | — | `#FFFFFF` | `#766397` | Official flag | `Brittany.txt` |
| `BRM` | Burma | Myanmar | `#34B233` | `#4C9900` | Official Flag | `Burma.txt` |
| `BRN` | Brunei | — | `#F7E017` | `#E6E600` | Official flag | `colors.txt` |
| `BUL` | Bulgaria | — | `#715865` | `#339B00` | Crusader Kings 2 | `colors.txt` |
| `BYA` | Buryatia | — | `#0039A6` | `#0040FF` | Official flag | `colors.txt` |
| `CAM` | Cambodia | — | `#E00025` | `#644796` | Official flag | `colors.txt` |
| `CAN` | Canada | — | `#D52B1E` | `#E93B3B` | Official flag | `colors.txt` |
| `CHI` | China | — | `#EE1C25` | `#28288C` | Official flag (PRC) | `colors.txt` |
| `CHL` | Chile | — | `#ECFFAE` | `#9B656B` | eRepublik (Old UI) | `colors.txt` |
| `COL` | Colombia | — | `#012A6C` | `#DEBB5B` | Civilization 6  (Gran Colombia) | `colors.txt` |
| `COR` | Corsica | — | `#000000` | `#6AB22E` | Official flag | `Corsica.txt` |
| `CRI` | Crimea | — | `#00A3DD` | `#FF5050` | Official flag (Crimean Tatar People) | `colors.txt` |
| `CRO` | Croatia | — | `#867ACC` | `#E646B4` | eRepublik (Old UI) | `colors.txt` |
| `CYP` | Cyprus | — | `#F6D27C` | `#FFCC00` | Total War: Rome II | `Cyprus.txt` |
| `DAH` | Benin | — | `#008751` | `#0033CC` | Official flag | `Dahomey.txt` |
| `DDR` | Germany | — | `#B3B2B8` | `#6A645F` | Civilization 5 | `East Germany.txt` |
| `DEN` | Denmark | — | `#C8102E` | `#99745D` | Official flag | `colors.txt` |
| `DJI` | Djibouti | — | `#6AB2E7` | `#006699` | Official flag | `Djibouti.txt` |
| `DOM` | Dominican Republic | — | `#002D62` | `#9882BF` | Official flag | `colors.txt` |
| `ECU` | Ecuador | — | `#FFDD00` | `#F99262` | Official flag | `colors.txt` |
| `EGY` | Egypt | — | `#FFFF2B` | `#E6E646` | Civilization 4 | `colors.txt` |
| `ELS` | El Salvador | — | `#0047AB` | `#9882BF` | Official flag | `colors.txt` |
| `ENG` | Britain | England | `#6D0200` | `#C9385D` | Civilization 5 | `colors.txt` |
| `EST` | Estonia | — | `#0072CE` | `#3287AF` | Official flag | `colors.txt` |
| `ETH` | Ethiopia | — | `#02280F` | `#9882BF` | Civilization 5 | `colors.txt` |
| `FIN` | Finland | — | `#FFFFFF` | `#CDD4E4` | Official flag | `colors.txt` |
| `FRA` | France | — | `#000099` | `#3971E4` | Official flag (Capet) | `colors.txt` |
| `GEO` | Georgia | — | `#F9F9F9` | `#FF9696` | Civilization 6 | `colors.txt` |
| `GER` | Germany | — | `#B3B2B8` | `#666057` | Civilization 5 | `colors.txt` |
| `GRE` | Greece | — | `#0D5EAF` | `#5DB5E3` | Official flag | `colors.txt` |
| `GRN` | Greenland | — | `#FFFFFF` | `#FF5050` | Official flag | `colors.txt` |
| `GUA` | Guatemala | — | `#4997D0` | `#483170` | Official flag | `colors.txt` |
| `HAI` | Haiti | — | `#00209F` | `#AE7171` | Official flag | `colors.txt` |
| `HOL` | Netherlands | — | `#FF9000` | `#CB8A4A` | Civilization 5 | `colors.txt` |
| `HUN` | Hungary | — | `#EA5946` | `#F97E62` | Total War: Medieval 2 | `colors.txt` |
| `INS` | Indonesia | — | `#6FD3DA` | `#FC3932` | Civilization 5 | `colors.txt` |
| `IRE` | Ireland | — | `#00340A` | `#509F5A` | Total War: Medieval 2 - Kingdoms | `colors.txt` |
| `IRQ` | Iraq | — | `#2D7639` | `#B27263` | Crusader Kings 2 | `colors.txt` |
| `ISR` | Israel | — | `#FFFFFF` | `#9882BF` | Israel | `colors.txt` |
| `ITA` | Italy | — | `#587D2D` | `#437F3F` | eRepublik (Old UI) | `colors.txt` |
| `JAM` | Jamaica | — | `#007749` | `#666600` | Official flag | `Jamaica.txt` |
| `JAP` | Japan | — | `#FFFFFF` | `#FFC9B2` | Civilization 5 | `colors.txt` |
| `KAL` | Kalmykia | — | `#FFC72C` | `#FFCC00` | Official flag | `colors.txt` |
| `KAZ` | Kazakhstan | — | `#00ABC2` | `#4BB8CB` | Official flag | `Kazakhstan.txt` |
| `KOR` | Korea | South Korea | `#0047A0` | `#FFF0C3` | Official flag | `colors.txt` |
| `KOS` | Kosovo | — | `#D0A650` | `#D0A650` | Official flag | `Kosovo.txt` |
| `KUR` | Kurdistan | — | `#EAB31E` | `#EAB31E` | Hearts of Iron 4 | `colors.txt` |
| `KYR` | Kyrgyzstan | — | `#FF0000` | `#994C00` | Official flag | `Kyrgyzstan.txt` |
| `LAT` | Latvia | — | `#9D2235` | `#4B4DBA` | Official flag | `colors.txt` |
| `LBA` | Libya | — | `#AA4A3C` | `#C8B45A` | Total War: Rome II | `colors.txt` |
| `LIT` | Lithuania | — | `#0C1EC8` | `#DBDB77` | Total War: Medieval 2 - Kingdoms | `colors.txt` |
| `LUX` | Luxembourg | — | `#00A3E0` | `#41AFB3` | Official flag | `colors.txt` |
| `MAC` | Macedonia | — | `#000000` | `#FF3333` | Total War: Rome | `Macedonia.txt` |
| `MAD` | Madagascar | — | `#F9423A` | `#FFFF99` | Official flag | `Madagascar.txt` |
| `MAN` | China | — | `#EE1C25` | `#FF7847` | Official flag (PRC) | `colors.txt` |
| `MAY` | Maya | — | `#009605` | `#FF5050` | Total War: Medieval 2 - Kingdoms | `colors.txt` |
| `MEX` | Mexico | — | `#006847` | `#689853` | Official flag | `colors.txt` |
| `MLI` | Mali | — | `#780001` | `#CCCCFF` | Civilization 6 | `Mali.txt` |
| `MNT` | Montenegro | — | `#CAA030` | `#4D5A69` | eRepublik (Old UI) | `colors.txt` |
| `MOL` | Moldova | — | `#B00000` | `#FFCCCC` | Official flag (principality) | `Moldova.txt` |
| `MON` | Mongolia | — | `#F4E7AA` | `#666057` | Total War: Medieval 2 | `colors.txt` |
| `MOR` | Morocco | — | `#910200` | `#663300` | Civilization 5 | `Morocco.txt` |
| `NAV` | Basque Country | — | `#009B48` | `#FCE93A` | Official flag | `Navarra.txt` |
| `NEP` | Nepal | — | `#E52320` | `#9882BF` | Official flag (1856-1930) | `colors.txt` |
| `NIC` | Nicaragua | — | `#0067C6` | `#92B3BF` | Official flag | `colors.txt` |
| `NMB` | Namibia | — | `#002F6C` | `#E5CCFF` | Official flag | `Namibia.txt` |
| `NOR` | Norway | — | `#80241A` | `#6F4747` | Total War: Medieval 2 - Kingdoms | `colors.txt` |
| `NZL` | New Zealand | — | `#012169` | `#9882BF` | Official flag | `colors.txt` |
| `PAK` | Pakistan | — | `#01411C` | `#006600` | Official flag | `colors.txt` |
| `PAR` | Paraguay | — | `#241265` | `#3971E4` | eRepublik (Old UI) | `colors.txt` |
| `PER` | Iran | Persia | `#12CCF5` | `#477161` | Civilization 4 | `colors.txt` |
| `PLU` | Palau | — | `#0099FF` | `#3399FF` | Official flag | `colors.txt` |
| `POL` | Poland | — | `#780001` | `#D6668B` | Civilization 6 | `colors.txt` |
| `POR` | Portugal | — | `#006035` | `#277446` | Official flag | `colors.txt` |
| `PRC` | China | — | `#EE1C25` | `#F50C37` | Official flag (PRC) | `colors.txt` |
| `PRU` | Peru | — | `#D91023` | `#C4BDCC` | Official flag | `colors.txt` |
| `QAT` | Qatar | — | `#8A1538` | `#800000` | Official flag | `Qatar.txt` |
| `RAJ` | India | — | `#128807` | `#E28728` | Civilization 5 | `colors.txt` |
| `RNG` | China | — | `#EE1C25` | `#FFBF00` | Official flag (PRC) | `colors.txt` |
| `ROM` | Romania | — | `#FCD116` | `#D7C448` | Official flag | `colors.txt` |
| `SAF` | South Africa | — | `#994D99` | `#C36BA0` | eRepublik (Old UI) | `colors.txt` |
| `SAX` | Saxony | — | `#000000` | `#666600` | Total War: Medieval 2 | `colors.txt` |
| `SCO` | Scotland | — | `#00105E` | `#E8E800` | Total War: Medieval 2 | `Scotland.txt` |
| `SEN` | Senegal | — | `#00853F` | `#CC3300` | Official flag | `Senegal.txt` |
| `SER` | Serbia | — | `#C6363C` | `#A06E6E` | Official flag | `colors.txt` |
| `SIA` | Siam | — | `#F5E637` | `#ABBE98` | Civilization 5 | `colors.txt` |
| `SIE` | Sierra Leone | — | `#1EB53A` | `#CC66FF` | Official flag | `Sierra Leone.txt` |
| `SLV` | Slovenia | — | `#7DB1C6` | `#66B2FF` | eRepublik (Old UI) | `Slovenia.txt` |
| `SNG` | Singapore | — | `#ED2939` | `#CC0000` | Official flag | `colors.txt` |
| `SOV` | Russia | Soviet Union | `#7D0D18` | `#7D0D18` | Hearts of Iron 4 | `colors.txt` |
| `SPA` | Spain | — | `#FABD00` | `#F2CD5E` | Official flag | `Spain.txt` |
| `SPB` | Spain | — | `#FABD00` | `#F2CD5E` | Official flag | `Spain.txt` |
| `SPC` | Spain | — | `#FABD00` | `#F2CD5E` | Official flag | `Spain.txt` |
| `SPD` | Spain | — | `#FABD00` | `#F2CD5E` | Official flag | `Spain.txt` |
| `SPR` | Spain | — | `#FABD00` | `#F2CD5E` | Official flag | `colors.txt` |
| `SRL` | Sri Lanka | — | `#8D153A` | `#CC0066` | Official flag | `Sri Lanka.txt` |
| `SUR` | Suriname | — | `#377E3F` | `#FFB266` | Official flag | `Suriname.txt` |
| `SWE` | Sweden | — | `#005293` | `#2484F7` | Official flag | `colors.txt` |
| `SWI` | Switzerland | — | `#DA291C` | `#E00505` | Official flag | `colors.txt` |
| `SYR` | Syria | — | `#FFF4AE` | `#646496` | Civilization 5 (Assyria) | `colors.txt` |
| `TAT` | Tartaria | — | `#D3B150` | `#FF3300` | Crusader Kings 2 | `colors.txt` |
| `TML` | East Timor | Timor Leste | `#DA291C` | `#800000` | Official flag | `colors.txt` |
| `TMS` | Turkmenistan | — | `#00843D` | `#004C99` | Official flag | `Turkmenistan.txt` |
| `TOG` | Togo | — | `#006A4E` | `#006600` | Crusader Kings 2 | `Togo.txt` |
| `TOS` | Grand Duchy of Tuscany | Tuscany | `#FFFFFF` | `#FF8080` | Official flag | `colors.txt` |
| `TRA` | Transylvania | — | `#1B4B8B` | `#D3CFAD` | Official flag | `Transylvania.txt` |
| `TRI` | Trinidad and Tobago | — | `#DA1A35` | `#606060` | Official flag | `Trinidad and Tobago.txt` |
| `TUR` | Turkey | — | `#237806` | `#ABBE98` | Total War: Medieval 2 | `colors.txt` |
| `TZN` | Tanzania | — | `#1EB53A` | `#FFCC99` | Official flag | `Tanzania.txt` |
| `UKR` | Ukraine | — | `#0057B7` | `#0050E6` | Official flag | `colors.txt` |
| `UZB` | Uzbekistan | — | `#008BAF` | `#006666` | Official flag | `Uzbekistan.txt` |
| `VEN` | Venezuela | — | `#CB7BD2` | `#ABBE98` | eRepublik (Old UI) | `colors.txt` |
| `VGE` | Volga Germany | — | `#999999` | `#999999` | Hearts of Iron 4 | `colors.txt` |
| `VIN` | Vietnam | — | `#F7D801` | `#E6DF32` | Civilization 6 | `colors.txt` |
| `WGR` | Germany | — | `#B3B2B8` | `#786E59` | Civilization 5 | `West Germany.txt` |
| `WLS` | Wales | — | `#2BA224` | `#FF0000` | Total War: Medieval 2 - Kingdoms | `Wales.txt` |
| `YUG` | Yugoslavia | — | `#48497E` | `#48497E` | Hearts of Iron 4 | `colors.txt` |
| `YUN` | Yunnan | — | `#729450` | `#729450` | Hearts of Iron 4 | `colors.txt` |

Seven mappings are no-ops against vanilla because the palette value came from the same game: `AFA`, `KOS`, `KUR`, `SOV`, `VGE`, `YUG`, and `YUN`. Four palette rows are shared by more than one tag: Spain (`SPA`, `SPB`, `SPC`, `SPD`, `SPR`), China (`CHI`, `MAN`, `PRC`, `RNG`), Germany (`DDR`, `GER`, `WGR`), and Syria (`ASY`, `SYR`).

## Imperator: Rome

| Tag | Country | Palette entry | New colour | Vanilla colour | Source | Output file |
|---|---|---|---|---|---|---|
| `ALB` | Albania | — | `#AC2E26` | `#DD8A45` | eRepublik (Old UI) | `caucasiamesopotamia/albania.txt` |
| `ANG` | Anglia | England | `#6D0200` | `#8C2528` | Civilization 5 | `germania/anglia.txt` |
| `ARM` | Armenia | — | `#207355` | `#AC3A34` | Total War: Rome | `caucasiamesopotamia/armenia.txt` |
| `ARS` | Arachosia | — | `#4A484B` | `#0D7C41` | Total War: Rome II | `bactria/arachosia.txt` |
| `ATH` | Athens | — | `#6386A4` | `#138BF4` | Total War: Rome II | `greece/athens.txt` |
| `AVN` | Arvernia | — | `#24412D` | `#0B0C96` | Total War: Rome II | `gaul/arverni.txt` |
| `BYZ` | Byzantium | Eastern Roman Empire | `#460076` | `#79358C` | Civilization 5 (Rome) | `balkans.txt` |
| `CAS` | Castile | Castille | `#F3D117` | `#EB8F0E` | Crusader Kings 2 | `iberia.txt` |
| `CUA` | Charrua | Charrúa | `#CC7A00` | `#AF7E00` | Hearts of Iron 4 | `chaco.txt` |
| `AXM` | Aksum | Axum | `#857456` | `#27821B` | Total War: Rome II | `africa/aksum.txt` |
| `BAC` | Bactria | Baktria | `#2B4E84` | `#D0183A` | Total War: Rome II | `bactria/bactria.txt` |
| `BIT` | Bithynia | — | `#95A4BB` | `#75B9EA` | Total War: Rome II | `anatolia/bithynia.txt` |
| `BOA` | Boihaemia | Czechia | `#00ab93` | `#63904E` | Age of Empires II HD (Teal) | `gaul/boioioi.txt` |
| `BRT` | Bruttia | — | `#558741` | `#0B28B4` | Total War: Rome (Romans (Brutii)) | `italia/bruttia.txt` |
| `BST` | Bastarnia | — | `#743734` | `#BF460C` | Total War: Rome II | `germania/bastarnae.txt` |
| `BUR` | Burgundia | Burgundy | `#860025` | `#E70A29` | Crusader Kings 2 | `germania/burgundia.txt` |
| `BYZ` | Byzantion | Eastern Roman Empire | `#460076` | `#9B1A83` | Civilization 5 (Rome) | `greece/byzantion.txt` |
| `CAP` | Cappadocia | — | `#A83F43` | `#A3975D` | Total War: Rome II | `anatolia/cappadocia.txt` |
| `CAR` | Carthage | — | `#CDCDCD` | `#4AAE55` | Civilization 5 | `africa/carthage.txt` |
| `CBI` | Cantabria | — | `#BEADA3` | `#873647` | Total War: Rome II | `iberia/cantabri.txt` |
| `CMB` | Cimbria | — | `#DDA960` | `#4B4B4C` | Total War: Rome II | `germania/cimbria.txt` |
| `COL` | Colchis | — | `#9D96A8` | `#00C66B` | Total War: Rome II | `caucasiamesopotamia/colchis.txt` |
| `CRS` | Cheruscia | — | `#323547` | `#6D42D9` | Total War: Rome II | `germania/cherusci.txt` |
| `CSS` | Cessetania | — | `#C7A77E` | `#6F6C93` | Total War: Rome II | `iberia/cessetani.txt` |
| `CYR` | Cyrenaica | — | `#22ABE6` | `#22ABE6` | Imperator: Rome | `africa/cyrenaica.txt` |
| `DAN` | Dania | Denmark | `#C8102E` | `#B6CB7E` | Official flag | `germania/dania.txt` |
| `DLM` | Delmatia | Dalmatia | `#C2CEC4` | `#0B1237` | Total War: Rome II | `illyria_dacia/delmatae.txt` |
| `DRI` | Daorsia | — | `#A67E41` | `#51120C` | Total War: Rome II | `illyria_dacia/daorsi.txt` |
| `DUM` | Dumnonia | — | `#943515` | `#F2D91D` | Total War: Rome II | `britannia/dumnonii.txt` |
| `EGY` | Egypt | — | `#FFFF2B` | `#8F8D80` | Civilization 4 | `africa/egypt.txt` |
| `EPI` | Epirus | — | `#0F298F` | `#C89927` | Official flag | `greece/epirus.txt` |
| `ETR` | Etruria | Etruscia | `#301EB4` | `#301EB4` | Imperator: Rome | `italia/etruscia.txt` |
| `EVS` | Eraviscia | — | `#603F33` | `#78DEFB` | Total War: Rome II | `illyria_dacia/eravisci.txt` |
| `GTE` | Getia | — | `#8D6B48` | `#70BE47` | Total War: Rome II | `illyria_dacia/getae.txt` |
| `GUN` | Genuatia | Genoa | `#BE1622` | `#550803` | Official flag | `italia/genuates.txt` |
| `ICE` | Icenia | Iceni | `#4674B0` | `#B21A39` | Total War: Rome II | `britannia/iceni.txt` |
| `INS` | Insubria | — | `#704B39` | `#1E1EE6` | Total War: Rome II | `italia/insubri.txt` |
| `KNO` | Knossos | — | `#B76849` | `#286516` | Total War: Rome II | `greece/knossos.txt` |
| `KSH` | Kush | — | `#F6D27C` | `#560D25` | Total War: Rome II | `africa/kush.txt` |
| `LSI` | Lusitania | — | `#ECC03B` | `#219116` | Total War: Rome II | `iberia/lusitani.txt` |
| `MAC` | Macedon | Macedonia | `#000000` | `#1029CA` | Total War: Rome | `greece/macedonia.txt` |
| `MAS` | Massilia | — | `#212540` | `#6EB496` | Total War: Rome II | `gaul/massilia.txt` |
| `MAU` | Mauretania | — | `#3ABC29` | `#B4D1CD` | Crusader Kings 2 | `africa/mauretania.txt` |
| `MCM` | Marcomannia | — | `#4D2819` | `#090B09` | Total War: Rome II | `germania/marcomannia.txt` |
| `MRY` | Maurya | India | `#128807` | `#BA8C30` | Civilization 5 | `india/mauryas.txt` |
| `NBT` | Nabatea | Nabataea | `#A05142` | `#0E141F` | Total War: Rome II | `arabia/nabatea.txt` |
| `ODR` | Odrysia | — | `#C2CEC4` | `#D0AF18` | Total War: Rome II | `greece/odrysia.txt` |
| `PAR` | Parthia | — | `#7DAB37` | `#666AC3` | Total War: Rome | `caucasiamesopotamia/parthia.txt` |
| `PCS` | Pictonia | — | `#4F360E` | `#B32F62` | Total War: Rome II | `gaul/pictones.txt` |
| `PON` | Pontus | — | `#0A647D` | `#9565BA` | Total War: Rome | `anatolia/pontus.txt` |
| `PRS` | Parisia | Paris | `#000C5C` | `#282A95` | Official flag | `gaul/parisii.txt` |
| `RAE` | Raetia | — | `#C4AA93` | `#CC15CB` | Total War: Rome II | `italia/raeti.txt` |
| `RGG` | Rugia | — | `#866846` | `#276402` | Total War: Rome II | `germania/rugiagermania.txt` |
| `RHO` | Rhodes | Rhodos | `#5568A2` | `#D73B1C` | Total War: Rome II | `anatolia/rhodes.txt` |
| `ROM` | Rome | — | `#8E001C` | `#8B100D` | Official flag | `italia/rome.txt` |
| `SCD` | Scordiscia | — | `#C3A35A` | `#65C028` | Total War: Rome II | `illyria_dacia/scordici.txt` |
| `SCY` | Scythia | — | `#D77319` | `#329864` | Total War: Rome | `greece/scythia_europea.txt` |
| `SEL` | Seleukid Empire | Seleucia | `#9B8080` | `#2879AD` | Total War: Rome | `caucasiamesopotamia/seleucid empire.txt` |
| `SHB` | Saba | — | `#79A568` | `#10BE4E` | Total War: Rome II - Imperator Augustus | `arabia/sheba.txt` |
| `SMN` | Semnonia | — | `#603433` | `#6FA15C` | Total War: Rome II - Imperator Augustus | `germania/semnonia.txt` |
| `SPA` | Sparta | — | `#600502` | `#96464E` | Total War: Rome II | `greece/sparta.txt` |
| `SRM` | Sarmatia | — | `#FFFF8D` | `#DE7C1C` | Total War: Rome - Barbarian Invasion | `greece/sarmatians.txt` |
| `SXS` | Frisia | — | `#F56414` | `#0BAAD4` | Crusader Kings 2 | `germania/saxones.txt` |
| `TBL` | Triballia | — | `#5A7E52` | `#0C5A1F` | Total War: Rome II | `illyria_dacia/triballoi.txt` |
| `TIT` | Teutonia | — | `#323232` | `#AFAF5A` | Crusader Kings 2 | `germania/teutonia.txt` |
| `TRE` | Thrace | — | `#73C3C3` | `#05A219` | Total War: Rome | `greece/thrace.txt` |
| `TUR` | Turdetania | — | `#B76849` | `#4A054F` | Total War: Rome II | `iberia/turdetani.txt` |
| `TVI` | Treveria | — | `#4E7D5D` | `#176C04` | Total War: Rome II | `gaul/treveri.txt` |
| `VNT` | Veneto | Venice | `#790303` | `#1414CB` | Total War: Medieval 2 | `italia/veneti.txt` |
| `VSC` | Vasconia | Basque Country | `#009B48` | `#E2D6CC` | Official flag | `iberia/vascones.txt` |

`CYR` and `ETR` are no-ops against vanilla because the palette value came from the same game. Every other file is rewritten with the palette primary, its vanilla `color2` and `ship_names` preserved.

## Europa Universalis V

Every mapped tag lives in a regional file whose complete body is shipped, with only the mapped tags' primary `color` key rewritten; every other block, and every `color2`, `color3`, and `unit_color*` key, is preserved byte-identical.

| Tag | Country | Palette entry | New colour | Vanilla colour | Source | Output file |
|---|---|---|---|---|---|---|
| `ACH` | Achaea | — | `#55B1D5` | `—` | Europa Universalis 5 | `balkans.txt` |
| `ALB` | Albania | — | `#AC2E26` | `—` | eRepublik (Old UI) | `balkans.txt` |
| `ALN` | Alania | — | `#243B1F` | `#DDC70C` | Total War: Rome II - Imperator Augustus | `caucasus.txt` |
| `ALT` | Altai | — | `#FFFFFF` | `#5A1782` | Official flag | `siberia.txt` |
| `AQN` | Aquitaine | — | `#9650AA` | `#2090CC` | Crusader Kings 2 | `france.txt` |
| `ARA` | Aragon | — | `#A66216` | `—` | Crusader Kings 2 | `iberia.txt` |
| `ARM` | Armenia | — | `#207355` | `—` | Total War: Rome | `caucasus.txt` |
| `ATH` | Athens | — | `#6386A4` | `—` | Total War: Rome II | `balkans.txt` |
| `ATU` | Asturias | — | `#0066FF` | `—` | Official flag | `iberia.txt` |
| `BDE` | Baden | — | `#E2001A` | `#A9A1DA` | Official flag | `south_germany.txt` |
| `BEI` | Brunei | — | `#F7E017` | `#FDF2B4` | Official flag | `indonesia.txt` |
| `BEN` | Benin | — | `#008751` | `#0BC540` | Official flag | `west_africa.txt` |
| `BOH` | Bohemia | Czechia | `#00ab93` | `#9FA9AD` | Age of Empires II HD (Teal) | `south_germany.txt` |
| `BOS` | Bosnia | — | `#002395` | `—` | Official flag | `balkans.txt` |
| `BRI` | Brittany | — | `#FFFFFF` | `#444C9A` | Official flag | `france.txt` |
| `BRT` | Buryatia | — | `#0039A6` | `#225033` | Official flag | `siberia.txt` |
| `BRY` | Bryansk | — | `#153397` | `#1AFCB9` | Official coat of arms | `russia.txt` |
| `BUG` | Buganda | — | `#003CC8` | `#68AE64` | Official flag | `east_africa.txt` |
| `BUL` | Bulgaria | — | `#715865` | `#D77A6E` | Crusader Kings 2 | `balkans.txt` |
| `BUR` | Burgundy | — | `#860025` | `#991048` | Crusader Kings 2 | `france.txt` |
| `BUU` | Burundi | — | `#C8102E` | `#ADD60F` | Official flag | `east_africa.txt` |
| `BYZ` | Byzantium | Eastern Roman Empire | `#460076` | `#79358C` | Civilization 5 (Rome) | `balkans.txt` |
| `CAS` | Castile | Castille | `#F3D117` | `#EB8F0E` | Crusader Kings 2 | `iberia.txt` |
| `CHI` | China | — | `#EE1C25` | `#D4C70B` | Official flag (PRC) | `east_asia.txt` |
| `CIR` | Circassia | Adygea | `#296912` | `#855229` | Official flag | `caucasus.txt` |
| `CNN` | Connacht | — | `#0C1C8D` | `#1E8F73` | Official flag | `british_isles.txt` |
| `COR` | Corsica | — | `#000000` | `#FDAC45` | Official flag | `italy.txt` |
| `CRH` | Carinthia | — | `#8CF0C8` | `#46A3CB` | Crusader Kings 2 | `south_germany.txt` |
| `CRI` | Crimea | — | `#00A3DD` | `#6191ED` | Official flag (Crimean Tatar People) | `steppes.txt` |
| `CRN` | Cornwall | — | `#943515` | `#5F1900` | Total War: Rome II | `british_isles.txt` |
| `CRO` | Croatia | — | `#867ACC` | `—` | eRepublik (Old UI) | `balkans.txt` |
| `CUA` | Charrua | Charrúa | `#CC7A00` | `#AF7E00` | Hearts of Iron 4 | `chaco.txt` |
| `CYP` | Cyprus | — | `#F6D27C` | `—` | Total War: Rome II | `anatolia.txt` |
| `DAN` | Denmark | — | `#C8102E` | `—` | Official flag | `_scandinavia.txt` |
| `ENG` | England | — | `#6D0200` | `—` | Civilization 5 | `british_isles.txt` |
| `EPI` | Epirus | — | `#0F298F` | `—` | Official flag | `balkans.txt` |
| `ETH` | Ethiopia | — | `#02280F` | `—` | Civilization 5 | `horn_of_africa.txt` |
| `FIN` | Finland | — | `#FFFFFF` | `—` | Official flag | `_scandinavia.txt` |
| `FLA` | Flanders | — | `#FEEA28` | `#FCE613` | Official flag | `lowlands.txt` |
| `FRA` | France | — | `#000099` | `#3C54D1` | Official flag (Capet) | `france.txt` |
| `FRI` | Frisia | — | `#F56414` | `#DA8A23` | Crusader Kings 2 | `lowlands.txt` |
| `GEN` | Genoa | — | `#BE1622` | `#AC262E` | Official flag | `italy.txt` |
| `GEO` | Georgia | — | `#F9F9F9` | `—` | Civilization 6 | `caucasus.txt` |
| `GLR` | Glarus | — | `#F00000` | `#713184` | Official flag | `south_germany.txt` |
| `GRL` | Greenland | — | `#FFFFFF` | `#B8706F` | Official flag | `_scandinavia.txt` |
| `HAB` | Austria | — | `#FFFFFF` | `#C54940` | Official flag | `south_germany.txt` |
| `HUN` | Hungary | — | `#EA5946` | `—` | Total War: Medieval 2 | `carpathia.txt` |
| `JAP` | Japan | — | `#FFFFFF` | `#CB9D89` | Civilization 5 | `east_asia.txt` |
| `JNG` | Junagarh | Junagadh | `#01411C` | `#C8E5ED` | Official flag | `india.txt` |
| `KHM` | Khmer | — | `#750073` | `—` | Civilization 6 | `south_east_asia.txt` |
| `KNG` | Kongo | — | `#F7D801` | `#8962BE` | Civilization 6 | `west_africa.txt` |
| `KOJ` | Jerusalem | — | `#EFEFEF` | `—` | Total War: Medieval 2 - Kingdoms | `crescent.txt` |
| `KUR` | Courland | — | `#B50023` | `#3A7149` | Official flag | `baltics.txt` |
| `LIT` | Lithuania | — | `#0C1EC8` | `—` | Total War: Medieval 2 - Kingdoms | `baltics.txt` |
| `LON` | León | Leon | `#FD9E33` | `#630E57` | Crusader Kings 2 | `iberia.txt` |
| `LUX` | Luxembourg | — | `#00A3E0` | `#2EBB46` | Official flag | `lowlands.txt` |
| `MAL` | Mali | — | `#780001` | `#3D7D23` | Civilization 6 | `west_africa.txt` |
| `MAM` | Egypt | — | `#FFFF2B` | `—` | Civilization 4 | `egypt.txt` |
| `MGE` | Mongolia | — | `#F4E7AA` | `#5B50A3` | Total War: Medieval 2 | `steppes.txt` |
| `MLO` | Milan | — | `#015209` | `#D0D270` | Total War: Medieval 2 | `italy.txt` |
| `MOR` | Morocco | — | `#910200` | `—` | Civilization 5 | `maghreb.txt` |
| `MPC` | Mapuche | — | `#004FCE` | `#59648F` | Civilization 6 | `chaco.txt` |
| `MVA` | Moravia | — | `#9E6624` | `—` | Crusader Kings 2 | `south_germany.txt` |
| `NAP` | Naples | — | `#FEDA00` | `—` | Official flag | `italy.txt` |
| `NAV` | Navarre | Navarra | `#967805` | `#940A00` | Crusader Kings 2 | `iberia.txt` |
| `NOR` | Norway | — | `#80241A` | `—` | Total War: Medieval 2 - Kingdoms | `_scandinavia.txt` |
| `NRM` | Normandy | — | `#D70000` | `#2163D1` | Total War: Medieval 2 | `france.txt` |
| `PAP` | Rome | — | `#8E001C` | `—` | Official flag | `italy.txt` |
| `PIS` | Pisa | — | `#C4C08C` | `#FF4E31` | Crusader Kings 2 | `italy.txt` |
| `POL` | Poland | — | `#780001` | `—` | Civilization 6 | `poland.txt` |
| `POR` | Portugal | — | `#006035` | `—` | Official flag | `iberia.txt` |
| `PRM` | Perm | — | `#CCBC7F` | `#9B825A` | Crusader Kings 2 | `russia.txt` |
| `SAV` | Savoy | — | `#CC0000` | `#8A2020` | Official flag | `france.txt` |
| `SCO` | Scotland | — | `#00105E` | `—` | Total War: Medieval 2 | `british_isles.txt` |
| `SER` | Serbia | — | `#C6363C` | `—` | Official flag | `balkans.txt` |
| `SIC` | Sicily | — | `#464646` | `—` | Total War: Medieval 2 | `italy.txt` |
| `SMO` | Smolensk | — | `#FF241C` | `—` | Official flag | `russia.txt` |
| `SON` | Songhai | — | `#D69113` | `—` | Civilization 5 | `west_africa.txt` |
| `STG` | St. Gallen | St Gallen | `#009944` | `#73684C` | Official flag | `south_germany.txt` |
| `SWE` | Sweden | — | `#005293` | `—` | Official flag | `_scandinavia.txt` |
| `SWI` | Switzerland | — | `#DA291C` | `—` | Official flag | `south_germany.txt` |
| `TIM` | Timurid | Timurid Empire | `#000000` | `#D50027` | Total War: Medieval 2 | `east_asia.txt` |
| `TRA` | Transylvania | — | `#1B4B8B` | `#7F1C5F` | Official flag | `carpathia.txt` |
| `TRE` | Trebizond | — | `#AA1E13` | `#6FCFB1` | Official flag (Empire of Trebizond) | `anatolia.txt` |
| `TUR` | Ottomans | Turkey | `#237806` | `#7ECB78` | Total War: Medieval 2 | `anatolia.txt` |
| `VEN` | Venice | — | `#790303` | `#913B3A` | Total War: Medieval 2 | `italy.txt` |
| `VLR` | Vladimir | — | `#579032` | `—` | Crusader Kings 2 | `russia.txt` |
| `WAL` | Wallachia | Romania | `#FCD116` | `—` | Official flag | `carpathia.txt` |
| `WLS` | Wales | — | `#2BA224` | `#FB00FF` | Total War: Medieval 2 - Kingdoms | `british_isles.txt` |
| `ZUR` | Zürich | Zurich | `#0093DD` | `#1F8CCD` | Official flag | `south_germany.txt` |

Europa Universalis V localises `BOH` as "Bohemia" (palette row `Czechia`), `BYZ` as "Byzantium" (palette row `Eastern Roman Empire`), `CAS` as "Castile" (palette row `Castille`), `CIR` as "Circassia" (palette row `Adygea`), `CUA` as "Charrua" (palette row `Charrúa`), `JNG` as "Junagarh" (palette row `Junagadh`), `LON` as "León" (palette row `Leon`), `NAV` as "Navarre" (palette row `Navarra`), `STG` as "St. Gallen" (palette row `St Gallen`), `TIM` as "Timurid" (palette row `Timurid Empire`), `TUR` as "Ottomans" (palette row `Turkey`), and `WAL` as "Wallachia" (palette row `Romania`). Some vanilla colours are defined through a named-colour reference (`color = map_danish`) rather than an inline `rgb` or `hsv` block, and the Vanilla colour column resolves those references; a handful resolve to none and are shown as `—`.

## Palette entries with no matching tag

Victoria 3 defines 835 country keys, and 145 Principal rows resolve to one of them. These rows resolve to none, so there is nothing to inject into:

Aargau, Abyssinia, Achaea, Achterhoek, Afar, African Union, Aland, Alania, Alemannia, American Samoa, Amsterdam, Anatolia, Anchorage, Angola, Antarctica, Antiochia, Aorsoia, Apulia, Aquitaine, Arachosia, Aruba, Arvernia, Athens, Axum, Azores, Aztec Empire, Babylon, Baktria, Bangladesh, Barbados, Bashkorotostan, Basque Country, Bastarnia, Belize, Berberia, Berlin, Bessarabia, Bharatpur, Bithynia, Bosnia, Botswana, Bruttia, Bryansk, Buckinghamshire, Bucovina, Burgundy, Burkina Faso, Caithness, Cantabria, Cape Verde, Cappadocia, Carinthia, Carpathia, Carthage, Castille, Cessetania, Ceuta, Charrúa, Chelyabinsk, Cheruscia, Chicago, Christmas Island, Cimbria, Cimmeria, Colchis, Colorado, Confederate States, Connacht, Cook Islands, Courland, Cree, Cumania, Curaçao, DR Congo, Dacia, Dahae, Dalmatia, Daorsia, Daylam, Djibouti, Dobrogea, Dominica, Dominican Republic, Durban, Eastern Roman Empire, Epirus, Eraviscia, Espirito Santo, Etruscia, European Union, Faroe Islands, French Polynesia, Friesland, Frisia, Galicia-Volhynia, Gambia, Garamantia, Gaul, Genoa, Getia, Gibraltar, Glarus, Gondwana, Groningen, Guam, Guernsey, Guinea Bissau, Hague, Hausaland, Holy Roman Empire, Hunnic Empire, Ianovo, Ibaraki, Iceni, Inca, Indiana, Ingria, Ingushetia, Insubria, Iskolat, Isle of Man, Jerusalem, Jämtland, Kalmar Union, Kansas, Khazaria, Kherson, Khmer, Knossos, Kosovo, Kush, Leon, Lesotho, Liechtenstein, Liguria, Lipetsk, Lombardy, Lotharingia, Lusitania, Macedonia, Maori, Marcomannia, Maryland, Massilia, Mauretania, Media, Milan, Moldova, Monaco, Moravia, Nabataea, Namibia, Naples, New Mexico, Niger, Normandy, North Korea, Northumbria, Novgorod, Nubia, Numidia, Odrysia, Ostergotaland, Ottawa, Outremer, Palau, Palmyra, Paris, Parthia, Pechenegs, Pergamon, Pictonia, Pisa, Pontus, Qatar, Raetia, Rajastan, Rhodesia, Rhodos, Romagna, Roxolania, Rugia, Saba, Sagartia, Sardinia, Sarmatia, Sassania, Saudi Arabia, Saurashtra, Scordiscia, Scythia, Seleucia, Semnonia, Senegal, Shizuoka, Shoshone, Sicily, Singapore, Slavia, Smolensk, Songhai, Sosnowiec, South Dakota, Soviet Union, Sparta, St Gallen, Stavropol, Sumeria, Suriname, Swabia, Taiwan, Tanzania, Tarascans, Terengganu, Teutonia, Thailand, Thrace, Thurgau, Timor Leste, Timurid Empire, Tlaxcala, Tocantins, Togo, Tokelau, Toronto, Transnistria, Trebizond, Treveria, Triballia, Trinidad and Tobago, Turdetania, Ulyanovsk, United States, Vandalia, Vastergotland, Vatican, Veraguas, Vietnam, Vladimir, Volga Bulgaria, Volga Germany, Volgograd, Warwickshire, Wendish Empire, Zurich.

Imperator: Rome defines 598 country keys, and 62 Principal rows resolve to one of them. These rows resolve to none, so there is no file to rewrite:

Aargau, Abkhazia, Abyssinia, Achaea, Achterhoek, Adygea, Afar, Afghanistan, African Union, Aland, Alania, Alaska, Alemannia, Algeria, Altai, American Samoa, Amsterdam, Anatolia, Anchorage, Andalusia, Angola, Antarctica, Antiochia, Aorsoia, Apache, Aquitaine, Arabia, Aragon, Argentina, Aruba, Asturias, Australia, Austria, Axum, Azerbaijan, Azores, Aztec Empire, Babylon, Baden, Bahamas, Bangladesh, Barbados, Bashkorotostan, Bavaria, Belarus, Belgium, Belize, Benin, Berberia, Berlin, Bessarabia, Bharatpur, Bhutan, Bolivia, Bosnia, Botswana, Brazil, Brittany, Brunei, Bryansk, Buckinghamshire, Bucovina, Buganda, Bulgaria, Burkina Faso, Burundi, Buryatia, Caithness, California, Cambodia, Canada, Cape Verde, Carinthia, Carpathia, Cascadia, Castille, Ceuta, Charrúa, Chechnya, Chelyabinsk, Chicago, Chile, China, Christmas Island, Cimmeria, Colombia, Colorado, Confederate States, Connacht, Cook Islands, Corsica, Courland, Cree, Crimea, Croatia, Cumania, Curaçao, Cyprus, DR Congo, Dacia, Dahae, Dalmatia, Daylam, Djibouti, Dobrogea, Dominica, Dominican Republic, Durban, Eastern Roman Empire, Ecuador, El Salvador, Espirito Santo, Estonia, Eswatini, Ethiopia, European Union, Faroe Islands, Finland, Flanders, France, French Polynesia, Friesland, Galicia-Volhynia, Gambia, Garamantia, Gaul, Georgia, Germany, Gibraltar, Glarus, Gondwana, Greece, Greenland, Groningen, Guam, Guatemala, Guernsey, Guinea Bissau, Hague, Haiti, Hausaland, Holy Roman Empire, Hungary, Hunnic Empire, Ianovo, Ibaraki, Iceni, Inca, Indiana, Indonesia, Ingria, Ingushetia, Iraq, Ireland, Iroquois, Iskolat, Isle of Man, Israel, Italy, Jamaica, Japan, Jerusalem, Junagadh, Jämtland, Kalmar Union, Kalmykia, Kansas, Kazakhstan, Khazaria, Kherson, Khmer, Kongo, Kosovo, Kurdistan, Kyrgyzstan, Latvia, Leon, Lesotho, Libya, Liechtenstein, Liguria, Lipetsk, Lithuania, Lombardy, Lotharingia, Louisiana, Luxembourg, Macedonia, Madagascar, Maghreb, Mali, Maori, Mapuche, Maryland, Maya, Media, Mexico, Milan, Moldova, Monaco, Mongolia, Montenegro, Moravia, Morocco, Myanmar, Nabataea, Namibia, Naples, Navarra, Nepal, Netherlands, New Brunswick, New Mexico, New Zealand, Nicaragua, Niger, Normandy, North Korea, Northumbria, Norway, Novgorod, Nubia, Numidia, Ostergotaland, Ottawa, Outremer, Pakistan, Palau, Palmyra, Paraguay, Pechenegs, Pergamon, Perm, Persia, Peru, Pisa, Poland, Polynesia, Portugal, Qatar, Quebec, Rajastan, Rhodesia, Rhodos, Romagna, Romania, Roxolania, Russia, Sagartia, Sahara, Sardinia, Sassania, Saudi Arabia, Saurashtra, Savoy, Saxony, Scandinavia, Senegal, Serbia, Shizuoka, Shoshone, Siam, Sicily, Sierra Leone, Singapore, Slavia, Slovenia, Smolensk, Songhai, Sosnowiec, South Africa, South Dakota, South Korea, Soviet Union, Spain, Sri Lanka, St Gallen, Stavropol, Sumeria, Suriname, Swabia, Sweden, Switzerland, Syria, Taiwan, Tanzania, Tarascans, Tartaria, Terengganu, Thailand, Thurgau, Timor Leste, Timurid Empire, Tlaxcala, Tocantins, Togo, Tokelau, Toronto, Transnistria, Transylvania, Trebizond, Trinidad and Tobago, Turkestan, Turkey, Turkmenistan, Tuscany, Ukraine, Ulyanovsk, United States, Uzbekistan, Vandalia, Vastergotland, Vatican, Venezuela, Veraguas, Vietnam, Vladimir, Volga Bulgaria, Volga Germany, Volgograd, Wales, Wallonia, Warwickshire, Wendish Empire, Yugoslavia, Yunnan, Zulu, Zurich.

Hearts of Iron IV defines 364 country keys, the fewest of the three, so it resolves the fewest palette rows; 124 resolve to a tag there.

A row that resolves to a tag is not automatically shipped. `Libya` resolves in Hearts of Iron IV (`LBA`) and Victoria 3 (`LBY`) and is shipped in both; `Savoy`, `Sierra Leone`, `Turkmenistan`, `Tuscany`, `Uzbekistan`, and `Wallonia` resolve in Victoria 3 but remain unmapped because no colour was selected for them.

## Notable entries

| Tag | Note |
|-----|------|
| `SCA` | The only Victoria 3 mapping whose value equals vanilla exactly. |
| `CYR`, `ETR` | Imperator no-ops: the palette values came from Imperator itself. |
| `AFA`, `KOS`, `KUR`, `SOV`, `VGE`, `YUG`, `YUN` | HOI4 no-ops: the palette values came from Hearts of Iron IV itself. |
| `LBY` | Victoria 3 Libya, a formation target only; added with the palette's Rome II Libya row. |
| `LBA` | Hearts of Iron IV Libya, linked from the same palette row. |
| `CNW` | Victoria 3 Cornwall, formable only; linked from the palette row `Cornwall` (alias `Dumnonia`). |
| `AXM`, `ICE`, `DLM`, `NBT`, `RHO` | Imperator links whose vanilla spelling differs from the palette (`Aksum`, `Icenia`, `Delmatia`, `Nabatea`, `Rhodes`). |
| `BAC` | Imperator Bactria, linked from the palette row `Baktria (alias Bactria)`. |
| `SPA` | Imperator Sparta, distinct from Hearts of Iron IV's `SPA` (Spain) and Victoria 3's `SPA` (Spain). |
| `CYP` | Linked in Hearts of Iron IV and Victoria 3, whose Cyprus colours now come from Total War: Rome II. |

## Related documents

- [components/mod-content.md](./components/mod-content.md) — the file format.
- [flows/colour-authoring.md](./flows/colour-authoring.md) — adding a mapping.
- [behaviour/country-colour-override.md](./behaviour/country-colour-override.md) — what a player sees.