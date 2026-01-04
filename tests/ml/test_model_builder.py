from app.ml.model_builder import ModelBuilder


def test_model_builder_ouput_shape():
    builder = ModelBuilder()
    layers = [
        {'type': 'Dense', 'units': 32, 'activation': 'relu'},
        {'type': 'Dense', 'units': 2, 'activation': 'relu'}]
    model = builder.build_model(layers_config=layers)

    assert model.output_shape[-1] == 2