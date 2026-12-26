# GrainLens

Move the scale slider to compare two trained networks on the same specimen measurements. The browser processes uploaded CSV files locally.

**Would a closer camera change the predicted variety?**

[Try the lab](https://mustafa-elsherif.github.io/GrainLens/) · [Download releases](https://github.com/Mustafa-elsherif/GrainLens/releases) · [Pilot inquiries](SERVICES.md)


![GrainLens showing the magnification experiment and specimen measurements](docs/images/live.png)

At the dataset's original scale, the neural classifier using size and shape reached **92.95% accuracy**. Increasing lengths by 20% and areas by 44% reduced it to **49.80%**. A second network using only dimensionless ratios stayed at **78.96%**. This is a controlled calculation on descriptors. Physical camera changes can also affect segmentation.

## How it works

![How it works. Bean images: Measurements of 13,543 beans. 2,709 are kept for the test. Size and shape: One network sees lengths and areas. Shape only: The other sees ratios, which no camera can stretch. Rescale: Lengths grow by 20%, areas by 44%. Compare: Where the two disagree, a person looks.](docs/diagrams/how-it-works.webp)

## Try a batch

1. Change the slider from 100% to 120%. Both trained networks rescore all 2,709 held-out specimens locally.
2. Filter for disagreement and inspect the first-choice scores and candidate sets. The ellipse illustrates measured axes.
3. Load [example.csv](web/example.csv) or your own [six measurements](docs/DATA.md). No image upload is required. Accuracy is hidden for unlabeled batches.
4. Download a JSON review list. Row identifiers are included, raw measurements are excluded.

The review rule missed 64 of 191 size-model mistakes at original scale. This is a research and teaching tool. It cannot certify a commercial lot.

## Model comparison

![What a closer camera does. Accuracy before and after lengths grow by 20%.](docs/diagrams/results.webp)

| Method | Size + shape accuracy | Shape-only accuracy |
|---|---:|---:|
| Class prior | 26.17% | 26.17% |
| Logistic regression | 92.65% | 76.26% |
| Histogram gradient boosting | **93.10%** | 78.00% |
| Neural network | 92.95% | **78.96%** |

The browser ships the neural pair for compact local inference. The tree benchmark is included in the [complete results](web/benchmark.json). See [methods](docs/METHODS.md) for confidence sets, split sizes and limitations.

## Run without a hosted API

```sh
git clone https://github.com/Mustafa-elsherif/GrainLens
cd GrainLens
python -m grain web/example.csv
python -m http.server 8080 --bind 127.0.0.1 --directory web
```

Open [localhost](http://127.0.0.1:8080). Python 3.12 can score CSV rows using only the standard library. [Training and tests](docs/REPRODUCE.md) · [MCP tools](docs/MCP.md) · [Security](SECURITY.md)

By Mustafa ElSherif. [MIT code license](LICENSE). Modified [Dry Bean data](https://doi.org/10.24432/C50S4B) by Murat Köklü and İlker Ali Özkan, UCI, CC BY 4.0.

## Image credit

Photograph · [Mixed dry beans](https://commons.wikimedia.org/wiki/File:Dry_beans.jpg) by QuimGil, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0). Resized and cropped for display under the same terms. The photograph is illustrative and separate from the benchmark data.
