from app.ml.model_builder import ModelBuilder

def test_model_builder_build():
    builder = ModelBuilder()
    result = builder.build()
    assert result == "model built"
