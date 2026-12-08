from app.model import predict

def test_prediction():
    assert abs(predict(11) - 23.0) < 0.01

def test_prediction_type():
    assert isinstance(predict(5), float)
