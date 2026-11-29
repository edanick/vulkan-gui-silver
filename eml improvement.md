# EML
> I want it to be possible to use eml to make GUI but also keep the programmatic way to do it with silver itself without the eml

make it possible to do it like this

```eml

Window (Logic = "filename.sr") {

    Button (OnClick = "FunctionName", Text, Class="X");

    ProgressBar (Name = "ProgressBar1", Width= 200, Height =500);
}

```


and add an "efficient css library ecss it's like scss (nested css but you can also have words like size, location)"

```ecss

.X {
    size: 200, 500;
    location: 0, 0;
}

Window {
    ProgressBar {

    }
}

```
