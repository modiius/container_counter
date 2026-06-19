# Counting Containers

## eCognition
First open eCognition (install if neccesarry).

In eCognition drag and drop the .dpr file from the eCognition folder. 
A prompt may pop-up asking to specify the elevation and intensity file paths, they are there in the eCognition/data folder. 

After that a result of the segmentation and classification should open. The rule set lets you re-run the whole process.     

## Python Program
First install [pixi](https://pixi.prefix.dev/latest/installation/).

Install the necessary dependencies for the project:

```bash
pixi install

```
Run the tiling-server / web-application:

```bash
pixi run server
```