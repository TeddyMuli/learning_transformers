#!/usr/bin/env python3
from transformers import pipeline

classifier = pipeline("sentiment-analysis")

res = classifier("Hello world")

print(res)
