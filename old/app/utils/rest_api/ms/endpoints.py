from enum import Enum


class Endpoint(str, Enum):
    BUNDLE = "entity/bundle"
    PRODUCT = "entity/product"
    PROCESSINGPLAN= "entity/processingplan"