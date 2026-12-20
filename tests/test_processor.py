from app.data.processor import normalize_train, process_payload

def test_normalize_train_radar_shape():
    train = normalize_train({"id":"ld-1","trainCode":"123","productName":"AVE",
        "latitude":40.4,"longitude":-3.7,"delayMinutes":12})
    assert train.id == "ld-1"
    assert train.delay_minutes == 12
    assert train.latitude == 40.4

def test_process_demo_shape():
    raw = {"source":"DEMO","trains":{"trains":[{"id":"T1","delayMinutes":4}]},
           "incidents":{"alerts":[{"id":"I1","title":"Aviso"}]}}
    data = process_payload(raw)
    assert len(data["trains"]) == 1
    assert len(data["incidents"]) == 1
