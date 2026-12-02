import json

from iot_lab.threads.mqtt_bridge import (
    SENSOR_ID_DEFAULT, SENSOR_TYPE_DEFAULT, message_to_reading,
)


def test_envelope_fields_pulled_out_of_payload():
    raw = json.dumps({"sensor_id": "E7", "sensor_type": "esp32",
                      "temperature_c": 23.5, "cooling_on": False}).encode()
    reading = message_to_reading(raw)
    assert reading["sensor_id"] == "E7"
    assert reading["sensor_type"] == "esp32"
    assert reading["payload"] == {"temperature_c": 23.5, "cooling_on": False}
    assert reading["ts"]    #stamped on receipt by the Pi


def test_defaults_when_message_omits_identity():
    reading = message_to_reading(b'{"humidity_pct": 40}')
    assert reading["sensor_id"] == SENSOR_ID_DEFAULT
    assert reading["sensor_type"] == SENSOR_TYPE_DEFAULT
    assert reading["payload"] == {"humidity_pct": 40}


def test_sensor_id_is_stringified():
    assert message_to_reading(b'{"sensor_id": 3}')["sensor_id"] == "3"


def test_unusable_messages_are_dropped():
    assert message_to_reading(b"not json") is None
    assert message_to_reading(b"\xff\xfe") is None
    assert message_to_reading(b"[1, 2, 3]") is None
