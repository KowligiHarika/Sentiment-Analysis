from app import predict
def test_prediction():
    assert predict("excellent wonderful") == "positive"
    assert predict("awful bad") == "negative"
