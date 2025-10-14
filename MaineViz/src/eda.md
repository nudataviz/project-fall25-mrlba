# Exploratory Data Analysis

```js
import * as Plot from "npm:@observablehq/plot";
import {feature, mesh} from "npm:topojson-client";
import * as d3 from "npm:d3";

const us = await FileAttachment("counties-albers-10m.json").json();
```

```js
const counties = feature(us, us.objects.counties);
const stateMesh = us.objects.states
  ? mesh(us, us.objects.states, (a, b) => a !== b)
  : null;
```

```js
const chart = Plot.plot({
  width: 975,
  height: 610,
  projection: "identity",
  marks: [
    Plot.geo(counties, {fill: "#e6e6e6", stroke: "#fff", strokeWidth: 0.5} ),
    stateMesh && Plot.geo(stateMesh, {stroke: "#000", strokeWidth: 0.5})
  ].filter(Boolean)
});
```

```js
display(chart)
```






# TODO:
### Figures illustrating exploratory data analysis (EDA) for your project

### Description of results

### Description of any unanticpated challenges or risks to project success


###### Reproducibility in accordance with general guidelines in http://github.com/ds5110/git-intro 
