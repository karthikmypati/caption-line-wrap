# Caption Line Wrap

Wrap each caption independently to a character budget. Keep long words intact and identify lines that still exceed the budget.

## Run locally

Use Python 3.11 or newer. All dependencies are in the standard library.

~~~sh
python main.py
python main.py example.json
python test_main.py
~~~

Copy the sample to a file outside this repository to try your own values. Pass its path to the program or use `python main.py -` to read JSON from standard input. The program writes its result to standard output. It makes no network calls.

## Example input

~~~json
{
  "width": 5,
  "captions": [
    "a red kite",
    "balloon"
  ]
}
~~~

## Expected output

~~~json
[
  {
    "lines": [
      "a red",
      "kite"
    ],
    "overflow": false
  },
  {
    "lines": [
      "balloon"
    ],
    "overflow": true
  }
]
~~~

## Second case

For this input

~~~json
{
  "width": 2,
  "captions": [
    ""
  ]
}
~~~

the result is

~~~json
[
  {
    "lines": [],
    "overflow": false
  }
]
~~~

## Reuse

Import `analyze` from `main.py` to call the same logic on a decoded JSON value. Match the field names, types and units in the examples. The tests check both cases above. The examples use illustrative data.
