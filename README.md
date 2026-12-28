# Face Shape Guide

Tools for Dify agents and workflows.

It knows 6 face shapes: oval, long, round, square, heart and diamond. For each shape it has 4 haircuts for women, 4 for men and glasses advice. It also tells you how common the shape is.

It uses no photo and makes no network requests. It stores nothing. The words are in English.

## Setup

Install the plugin and add its tools. It needs no key and no connection.

## Tools

- **Find a face shape:** the closest shape from 3 answers, with haircuts and glasses.
- **Haircuts and glasses:** ideas for one shape, for women, men or both.
- **How common each shape is:** how many in 100 women and men, for all adults or one age group.

| Question | Answers |
|---|---|
| length | `long`, `middle`, `short` |
| widest | `forehead`, `cheekbones`, `even` |
| jaw | `pointed`, `angular`, `soft` |

Source code: https://github.com/how-attractive-am-i/dify-face-shape-guide

## Where the numbers come from

Shares counted from 7,351 photos of adults aged 20 to 59 in the FairFace photo set (Kärkkäinen and Joo 2021). The haircut ideas come from the hairstyle rules of [How Attractive Am I](https://howattractiveami.org). To measure a face from a photo, use its [free face shape test](https://howattractiveami.org/face-shape-detector).

## Help and licence

Questions: support@howattractiveami.org. Licence: MIT.
