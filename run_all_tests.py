import tempfile
from pathlib import Path
from tests.test_intelligence_pipeline import test_pipeline_end_to_end
from tests.test_phases_17_23 import test_phases_17_to_23
from tests.test_phases_25_28 import test_phases_25_to_28
from tests.test_phases_29_32 import test_phases_29_to_32
from tests.test_phases_33_36 import test_phases_33_to_36
from tests.test_phases_37_40 import test_phases_37_to_40
from tests.test_phases_41_44 import test_phases_41_to_44
from tests.test_phases_45_54 import test_phases_45_to_54
from tests.test_phases_55_74 import test_phases_55_to_74
from tests.test_phases_75_100 import test_phases_75_to_100
from tests.test_phases_101_125 import test_phases_101_to_125
from tests.test_phases_126_165 import test_phases_126_to_165
from tests.test_phases_166_205 import test_phases_166_to_205
from tests.test_phases_206_255 import test_phases_206_to_255
from tests.test_phases_256_305 import test_phases_256_to_305
from tests.test_phases_306_355 import test_phases_306_to_355
from tests.test_phases_356_415 import test_phases_356_to_415
from tests.test_phases_416_475 import test_phases_416_to_475
from tests.test_phases_476_535 import test_phases_476_to_535
from tests.test_phases_536_615 import test_phases_536_to_615
from tests.test_phases_616_705 import test_phases_616_to_705
from tests.test_phases_706_805 import test_phases_706_to_805
from tests.test_phases_806_955 import test_phases_806_to_955
from tests.test_phases_956_1105 import test_phases_956_to_1105
from tests.test_phases_1106_1285 import test_phases_1106_to_1285
from tests.test_phases_1286_1535 import test_phases_1286_to_1535
from tests.test_phases_1536_1835 import test_phases_1536_to_1835
from tests.test_phases_1836_2185 import test_phases_1836_to_2185
from tests.test_phases_2186_2585 import test_phases_2186_to_2585
from tests.test_phases_2586_2985 import test_phases_2586_to_2985
from tests.test_phases_2986_3385 import test_phases_2986_to_3385
from tests.test_phases_3386_4185 import test_phases_3386_to_4185
from tests.test_phases_4186_4985 import test_phases_4186_to_4985
from tests.test_phases_4986_5785 import test_phases_4986_to_5785
from tests.test_phases_5786_6785 import test_phases_5786_to_6785

def main():
    test_pipeline_end_to_end()
    test_phases_17_to_23()
    test_phases_25_to_28()
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)
        test_phases_29_to_32(p)
        test_phases_33_to_36(p)
        test_phases_41_to_44(p)
        test_phases_101_to_125(p)
        test_phases_206_to_255(p)
        test_phases_306_to_355(p)
        test_phases_476_to_535(p)
        test_phases_536_to_615(p)
        test_phases_616_to_705(p)
        test_phases_706_to_805(p)
        test_phases_806_955(p)
        test_phases_1286_to_1535(p)
        test_phases_1536_1835(p)
        test_phases_1836_2185(p)
        test_phases_2186_2585(p)
        test_phases_2586_2985(p)
        test_phases_2986_3385(p)
        test_phases_3386_4185(p)
        test_phases_4186_4985(p)
        test_phases_4986_5785(p)
        test_phases_5786_6785(p)
    test_phases_37_to_40()
    test_phases_45_to_54()
    test_phases_55_to_74()
    test_phases_75_to_100()
    test_phases_126_to_165()
    test_phases_166_to_205()
    test_phases_256_to_305()
    test_phases_356_to_415()
    test_phases_416_to_475()
    test_phases_956_to_1105()
    test_phases_1106_to_1285()
    print("ALL TEST SUITES PASSED (Phases 1-6785 - FINAL)!")

if __name__ == "__main__":
    main()
