modal_config = {
    "modal_name" : "MiniLLm",
    "params" : {
        "layers" : 12,
        "hidden_dim" : 786,

    },
    "metrics" : [0.85, 0.91, 0.94]
}
print(modal_config["params"]["hidden_dim"])
modal_config["params"]["layers"] = 24
print(modal_config)
print(modal_config["metrics"][-1])