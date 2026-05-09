def extract_features(packet_data):

    features = {
        "packet_length": len(packet_data),
    }

    return features


if __name__ == "__main__":
    sample_packet = "network_packet_data"

    extracted = extract_features(sample_packet)

    print(extracted)