import pytest
from app.ml.model_builder import ModelBuilder

@pytest.fixture
def builder():
    return ModelBuilder()


def test_model_builder_instance(builder: ModelBuilder):
    assert isinstance(builder, ModelBuilder)

def test_model_builder_build(builder: ModelBuilder):
    result = builder.build()
    assert result == "model built"

