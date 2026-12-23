<a href="https://d-mars-org.github.io/openmct-dmars/"><picture><source media="(prefers-color-scheme: dark)" srcset="art/hero-dark.svg"><img src="art/hero-light.svg" width="100%" alt="Danny Dahan. Sensor readings rise as bars on Mars, fly across as points of light, and rise on Earth one step later."></picture></a>

I build data and AI platforms, and I lead the teams that run them. At PTC I head the group behind the company's central data and analytics platform: Snowflake, dbt, Airflow and the Cube semantic layer, serving 16 product lines. My work code is private; what you find here is what I build outside it.

### [Mission control for a simulated Mars mission](https://github.com/D-MARS-ORG/openmct-dmars) · [live demo](https://d-mars-org.github.io/openmct-dmars/)

Real habitat telemetry from the AMADEE-20 mission, seen live on Mars and ten minutes later on Earth. Built on NASA's Open MCT. I led software and IT for the mission.

<table>
<tr>
<td width="50%" valign="top"><a href="https://github.com/D-MARS-ORG/telemetry-base-station"><picture><source media="(prefers-color-scheme: dark)" srcset="art/pipeline-dark.svg"><img src="art/pipeline-light.svg" width="100%" alt="Readings flow from four places through an MQTT base station to a dashboard"></picture></a><br><b>The original pipeline</b><br><a href="https://github.com/D-MARS-ORG/telemetry-nodes">Sensor nodes</a> (ESP32, C++) and the <a href="https://github.com/D-MARS-ORG/telemetry-base-station">base station</a> (MQTT, Python) that fed the dashboard.</td>
<td width="50%" valign="top"><a href="https://github.com/dldg/paleo-hebrew-fonts"><picture><source media="(prefers-color-scheme: dark)" srcset="art/letters-dark.svg"><img src="art/letters-light.svg" width="100%" alt="The 22 Paleo-Hebrew letters turn from carved to handwritten and back"></picture></a><br><b><a href="https://github.com/dldg/paleo-hebrew-fonts">Ktav Ivri</a></b><br>Two open-source Paleo-Hebrew font families, built with Python. Early draft, with the letters checked against ancient inscriptions.</td>
</tr>
</table>

**Tools I use:** Python · SQL · Snowflake · dbt · Airflow · Cube · Terraform · RAG and MCP · Claude Code, Cursor and GitHub Copilot

<details>
<summary>What is the top picture showing?</summary>
<br>

Real data. The bars are eCO2 readings from the habitat on 17 October 2021, one every ten minutes, on a log scale. The tallest is 37,430 ppm. Each reading takes ten minutes to reach Earth, so Earth is always one bar behind.

The pictures are plain SVG files with no JavaScript, drawn by [a Python script](studio/build.py).

</details>
