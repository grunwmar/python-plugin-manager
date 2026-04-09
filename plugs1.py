from plm import PluginManager


@PluginManager.as_plugin("read")
def plugin_read_file(fname):
    print(f"Reading file {fname}")


@PluginManager.as_plugin("write")
def plugin_write_file(fname):
    print(f"Writing to file {fname}")
