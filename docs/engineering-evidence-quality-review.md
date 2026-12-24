# Engineering evidence quality review

Checked on **2026-12-24** against the 14 main commits below. The [index](../data/engineering-evidence.json) identifies the merged PR for each commit. For all 13 executable projects, the main push run matches the commit and every listed job succeeded. Foundations contains documentation only.

To recheck the snapshot, run `python scripts/check_live_evidence.py` from this Profile checkout with Python 3.10+ and an authenticated GitHub CLI. The [read-only checker](../scripts/check_live_evidence.py) checks main, the merged PR, tracked files, run identity and job results. A changed main or unavailable API returns a nonzero exit code. A snapshot check does not rerun the tests.

## Commit and evidence matrix

| Repository | Current `main` = snapshot SHA | Source / test | Successful main CI |
| --- | --- | --- | --- |
| [Embedded-OTA-Update-Lab](https://github.com/REliasCheng/Embedded-OTA-Update-Lab) | `0cec602fa2c1f890eb7ea8e2e98e759e5762ef6a` | [Source](https://github.com/REliasCheng/Embedded-OTA-Update-Lab/blob/0cec602fa2c1f890eb7ea8e2e98e759e5762ef6a/src/ota_update.c) · [Test](https://github.com/REliasCheng/Embedded-OTA-Update-Lab/blob/0cec602fa2c1f890eb7ea8e2e98e759e5762ef6a/tests/test_ota_update.c) | [success](https://github.com/REliasCheng/Embedded-OTA-Update-Lab/actions/runs/40311425747) |
| [ARM-Cortex-M-Development-Lab](https://github.com/REliasCheng/ARM-Cortex-M-Development-Lab) | `4dacc2464a847d58012d9c4e99b4d0e34b1d78fb` | [Source](https://github.com/REliasCheng/ARM-Cortex-M-Development-Lab/blob/4dacc2464a847d58012d9c4e99b4d0e34b1d78fb/src/control_app.c) · [Test](https://github.com/REliasCheng/ARM-Cortex-M-Development-Lab/blob/4dacc2464a847d58012d9c4e99b4d0e34b1d78fb/tests/test_control_app.c) | [success](https://github.com/REliasCheng/ARM-Cortex-M-Development-Lab/actions/runs/40318386452) |
| [FreeRTOS-Embedded-Lab](https://github.com/REliasCheng/FreeRTOS-Embedded-Lab) | `e65cec6eb5f02fd6e9e8dd2cbf416ea4586d0510` | [Source](https://github.com/REliasCheng/FreeRTOS-Embedded-Lab/blob/e65cec6eb5f02fd6e9e8dd2cbf416ea4586d0510/app/rtos_demo.c) · [Test](https://github.com/REliasCheng/FreeRTOS-Embedded-Lab/blob/e65cec6eb5f02fd6e9e8dd2cbf416ea4586d0510/tests/test_processing.c) | [success](https://github.com/REliasCheng/FreeRTOS-Embedded-Lab/actions/runs/40321931576) |
| [LVGL-Embedded-GUI-Lab](https://github.com/REliasCheng/LVGL-Embedded-GUI-Lab) | `9f25f939215fe4875e4dbf9a2641c957155ed55d` | [Source](https://github.com/REliasCheng/LVGL-Embedded-GUI-Lab/blob/9f25f939215fe4875e4dbf9a2641c957155ed55d/app/dashboard_ui.c) · [Test](https://github.com/REliasCheng/LVGL-Embedded-GUI-Lab/blob/9f25f939215fe4875e4dbf9a2641c957155ed55d/tests/dashboard_headless.c) | [success](https://github.com/REliasCheng/LVGL-Embedded-GUI-Lab/actions/runs/51535790397) |
| [Wireless-IoT-Embedded-Lab](https://github.com/REliasCheng/Wireless-IoT-Embedded-Lab) | `d5e3d32cba2076b96330b131da6f7a56dd9870ca` | [Source](https://github.com/REliasCheng/Wireless-IoT-Embedded-Lab/blob/d5e3d32cba2076b96330b131da6f7a56dd9870ca/app/host_mqtt_device.c) · [Test](https://github.com/REliasCheng/Wireless-IoT-Embedded-Lab/blob/d5e3d32cba2076b96330b131da6f7a56dd9870ca/tests/mqtt_integration.py) | [success](https://github.com/REliasCheng/Wireless-IoT-Embedded-Lab/actions/runs/43689352144) |
| [ARM-Linux-Embedded-Lab](https://github.com/REliasCheng/ARM-Linux-Embedded-Lab) | `682246f2cbee1342cfc668ab027630ef18fd52e3` | [Source](https://github.com/REliasCheng/ARM-Linux-Embedded-Lab/blob/682246f2cbee1342cfc668ab027630ef18fd52e3/src/linux_device_port.c) · [Test](https://github.com/REliasCheng/ARM-Linux-Embedded-Lab/blob/682246f2cbee1342cfc668ab027630ef18fd52e3/tests/pty_integration.py) | [success](https://github.com/REliasCheng/ARM-Linux-Embedded-Lab/actions/runs/40444152160) |
| [Embodied-Robotics-Arm-Lab](https://github.com/REliasCheng/Embodied-Robotics-Arm-Lab) | `b21e2f47bf82f3fbe623fa2343a8ac768a716173` | [Source](https://github.com/REliasCheng/Embodied-Robotics-Arm-Lab/blob/b21e2f47bf82f3fbe623fa2343a8ac768a716173/offline_control/controller.py) · [Test](https://github.com/REliasCheng/Embodied-Robotics-Arm-Lab/blob/b21e2f47bf82f3fbe623fa2343a8ac768a716173/tests_offline/test_control.py) | [success](https://github.com/REliasCheng/Embodied-Robotics-Arm-Lab/actions/runs/40472442405) |
| [Python-Host-Application-Lab](https://github.com/REliasCheng/Python-Host-Application-Lab) | `48383cca434d462157d9e7763d57ec37029fb8b9` | [Source](https://github.com/REliasCheng/Python-Host-Application-Lab/blob/48383cca434d462157d9e7763d57ec37029fb8b9/src/host_app/core/application.py) · [Test](https://github.com/REliasCheng/Python-Host-Application-Lab/blob/48383cca434d462157d9e7763d57ec37029fb8b9/tests/test_gui.py) | [success](https://github.com/REliasCheng/Python-Host-Application-Lab/actions/runs/51537014182) |
| [Embedded-C-Cpp-Learning](https://github.com/REliasCheng/Embedded-C-Cpp-Learning) | `35d84677d86467fa4cbdda2345d6e2f7274940c6` | [Source](https://github.com/REliasCheng/Embedded-C-Cpp-Learning/blob/35d84677d86467fa4cbdda2345d6e2f7274940c6/projects/06_%E7%BB%BC%E5%90%88%E8%BD%AF%E4%BB%B6%E5%AE%9E%E8%B7%B5/%E5%B5%8C%E5%85%A5%E5%BC%8F%E5%91%BD%E4%BB%A4%E5%A4%84%E7%90%86%E6%A1%86%E6%9E%B6/practice/src/command.c) · [Test](https://github.com/REliasCheng/Embedded-C-Cpp-Learning/blob/35d84677d86467fa4cbdda2345d6e2f7274940c6/projects/06_%E7%BB%BC%E5%90%88%E8%BD%AF%E4%BB%B6%E5%AE%9E%E8%B7%B5/%E5%B5%8C%E5%85%A5%E5%BC%8F%E5%91%BD%E4%BB%A4%E5%A4%84%E7%90%86%E6%A1%86%E6%9E%B6/tests/test_command_framework.c) | [success](https://github.com/REliasCheng/Embedded-C-Cpp-Learning/actions/runs/44434257539) |
| [C51-Board-Lab](https://github.com/REliasCheng/C51-Board-Lab) | `87a3345963238305c6ebc2d11ee79436aba818f0` | [Source](https://github.com/REliasCheng/C51-Board-Lab/blob/87a3345963238305c6ebc2d11ee79436aba818f0/projects/06_%E7%BB%BC%E5%90%88%E5%BA%94%E7%94%A8/board-resource-planner/practice/src/board_resources.c) · [Test](https://github.com/REliasCheng/C51-Board-Lab/blob/87a3345963238305c6ebc2d11ee79436aba818f0/projects/06_%E7%BB%BC%E5%90%88%E5%BA%94%E7%94%A8/board-resource-planner/tests/test_board_resources.c) | [success](https://github.com/REliasCheng/C51-Board-Lab/actions/runs/51528303428) |
| [STC8-MCU-Learning](https://github.com/REliasCheng/STC8-MCU-Learning) | `c517009a25e3560074f76a20274dc04956c1cdf2` | [Source](https://github.com/REliasCheng/STC8-MCU-Learning/blob/c517009a25e3560074f76a20274dc04956c1cdf2/platform/stc8/stc8_uart_sdcc.c) · [Test](https://github.com/REliasCheng/STC8-MCU-Learning/blob/c517009a25e3560074f76a20274dc04956c1cdf2/tests/test_uart_frame.c) | [success](https://github.com/REliasCheng/STC8-MCU-Learning/actions/runs/40626106552) |
| [stc89c52-learning](https://github.com/REliasCheng/stc89c52-learning) | `e1350c5d253ab1e786ba9f18f2e442f183a84c1b` | [Source](https://github.com/REliasCheng/stc89c52-learning/blob/e1350c5d253ab1e786ba9f18f2e442f183a84c1b/projects/13_%E7%8E%AF%E5%A2%83%E4%B8%8E%E6%97%B6%E9%92%9F%E4%BF%A1%E6%81%AF%E7%BB%88%E7%AB%AF/practice/core/terminal_app.c) · [Test](https://github.com/REliasCheng/stc89c52-learning/blob/e1350c5d253ab1e786ba9f18f2e442f183a84c1b/projects/13_%E7%8E%AF%E5%A2%83%E4%B8%8E%E6%97%B6%E9%92%9F%E4%BF%A1%E6%81%AF%E7%BB%88%E7%AB%AF/practice/tests/test_terminal_app.c) | [success](https://github.com/REliasCheng/stc89c52-learning/actions/runs/40628442826) |
| [BlueBridgeCup-MCU](https://github.com/REliasCheng/BlueBridgeCup-MCU) | `1b2ad0634c7d7abb64970b49a6e40212ef498559` | [Source](https://github.com/REliasCheng/BlueBridgeCup-MCU/blob/1b2ad0634c7d7abb64970b49a6e40212ef498559/practice/peripheral-driver-corrections/peripheral_policy.c) · [Test](https://github.com/REliasCheng/BlueBridgeCup-MCU/blob/1b2ad0634c7d7abb64970b49a6e40212ef498559/practice/peripheral-driver-corrections/tests/test_peripheral_policy.c) | [success](https://github.com/REliasCheng/BlueBridgeCup-MCU/actions/runs/43686944976) |
| [Embedded-Systems-Foundations](https://github.com/REliasCheng/Embedded-Systems-Foundations) | `96b84bf6b8f7372f4e5c37ca63f60c04587d94ff` | [Documentation](https://github.com/REliasCheng/Embedded-Systems-Foundations/blob/96b84bf6b8f7372f4e5c37ca63f60c04587d94ff/README.md) · N/A | N/A (documentation) |

## What was repeated on 2026-12-24

The table distinguishes fresh local checks from the main CI records above. The host C compiler was MinGW GCC 16.1.0. The SDCC 4.6.4 build checks compared two independent outputs per project. HEX digests below identify the local files and depend on the compiler version.

| Project | Check and outcome | Limit |
| --- | --- | --- |
| Python Host | 102 local tests passed. The configured core, model, protocol and mock backend coverage reached 100% | Mock serial and offscreen Qt |
| Embedded C/C++ | Five strict-warning suites passed, including command parsing and console integration | Host execution |
| C51 | 13 planner cases and 10 CLI checks passed | Static allocation model |
| OTA | 7 Python and 44 C checks passed across planning, blocks, images, flash and updates | Simulated storage |
| Cortex-M | 14 control tests passed | No target ISR timing |
| FreeRTOS | 7 processing tests passed locally. Kernel execution is covered by the linked main CI | Host Port |
| LVGL | 311 transient allocation failures passed cleanup and recreation on MinGW and in each of the three Linux jobs | One failed allocation during creation |
| Wireless | Device model passed locally. [Fresh Linux broker and sanitizer runs](https://github.com/REliasCheng/Wireless-IoT-Embedded-Lab/actions/runs/51535586033) passed all three jobs | Loopback MQTT |
| ARM Linux | Frame protocol passed locally. [Fresh Linux run](https://github.com/REliasCheng/ARM-Linux-Embedded-Lab/actions/runs/51535588969) passed all five jobs including PTY, QEMU user and Kbuild | No module load |
| Robotics | 25 offline tests passed | Fake Bus only |
| STC8 | 48 host checks passed and two HEX files matched | No instruction run |
| STC89 | 20 terminal tests and adapter checks passed. Matching builds and 500,000 generic C52 instructions | Synthetic diagnostics |
| BlueBridge | Seven host programs passed, including IIC NACK and DS18B20 delay checks. Matching builds and 500,000 generic C52 instructions | No electrical timing |
| Foundations | Six relative Markdown file references resolved | Navigation only |

<details>
<summary>Local SDCC Intel HEX SHA-256 values</summary>

- STC8-MCU-Learning — `5c90447ddb8d64b7dfa9d3e47c018b57d8e54e1182187c2c85e655c90d06ff54`
- stc89c52-learning — `44aa5792bd42552e42f84db452bab0dfba73c14f0dd3a50fbdfcf7a23ddd14df`
- BlueBridgeCup-MCU — `5f6f51c8763c199b96076e9133279a846ada5c5408f58468cfaac045d7517567`

</details>

## Independent verification dimensions

`Host integration` names the actual dependency or simulation; it does not imply a device. `Target build` is compilation/linkage for a non-host architecture, and `CPU simulation` means target instructions executed. `Hardware` requires physical-device evidence. No project has that evidence here.

| Repository | Host unit | Host integration | Target build | CPU simulation | Hardware | Main limitation / quality risk | Action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Embedded-OTA-Update-Lab | Yes | Flash simulator | No | No | No | No physical flash/power-loss proof | Retain scope |
| ARM-Cortex-M-Development-Lab | Yes | Host demo | No | No | No | No target/ISR timing | Retain scope |
| FreeRTOS-Embedded-Lab | Yes | Real Kernel Host Port | No | No | No | No MCU scheduler timing | Retain scope |
| LVGL-Embedded-GUI-Lab | Yes | Real LVGL + SDL2 | No | No | No | No LCD/touch target | Retain scope |
| Wireless-IoT-Embedded-Lab | Yes | Real loopback Broker | No | No | No | No Wi-Fi/TLS/cloud | Retain scope |
| ARM-Linux-Embedded-Lab | Yes | Real PTY | AArch64 userspace; x86 module | QEMU user | No | No RK3566 boot/module load | Retain scope |
| Embodied-Robotics-Arm-Lab | Yes | Fake Bus | No | No | No | No motor/E-stop proof | Retain scope |
| Python-Host-Application-Lab | Yes | Qt + mock serial | No | No | No | Mock is not a device | Retain scope |
| Embedded-C-Cpp-Learning | Yes | Host console | No | No | No | No ISR/MCU execution | Retain scope |
| C51-Board-Lab | Yes | No | No | No | No | Static resource model only | Retain scope |
| STC8-MCU-Learning | Yes | Host adapter | SDCC MCS-51 | No | No | No instruction/board runtime | Retain scope |
| stc89c52-learning | Yes | Host adapter | SDCC MCS-51 | Generic C52 | No | No RTC/OLED/EEPROM board proof | Retain scope |
| BlueBridgeCup-MCU | Yes | Host policy | IAP15 SDCC | Generic C52 | No | No CT107D external I/O | Retain scope |
| Embedded-Systems-Foundations | N/A | N/A | N/A | N/A | No | Documentation only | Retain scope |

## Source provenance and dependency boundaries

The matrix attributes the **linked implementation** to the repository, not every file in a historical tree. A Git commit and a passing test establish traceability, not copyright ownership or redistribution rights. Root licenses do not relicense external packages, vendor code or course material. The scope below was checked against current READMEs, tracked files, dependency declarations and notices; it is not a new file-by-file rights clearance.

| Repositories | Boundary relevant to a technical interview |
| --- | --- |
| Python Host | Repository application code; PyQt5 and pyserial are optional installed dependencies, not evidence of a connected device. |
| Embedded C/C++ and C51 Board | Linked practice modules and tests are the demonstrated work. Historical learning directories should not be presented as independently rights-cleared wholesale. |
| OTA and Cortex-M | Portable host modules are the demonstrated work. Vendor MCU libraries, boot chain and hardware drivers are outside the tested implementation. |
| FreeRTOS | Repository application and tests use the official V11.3.2 Kernel as a pinned Git submodule; see [notices](https://github.com/REliasCheng/FreeRTOS-Embedded-Lab/blob/e65cec6eb5f02fd6e9e8dd2cbf416ea4586d0510/THIRD_PARTY_NOTICES.md). The Kernel is not a repository-authored scheduler. |
| LVGL | Repository dashboard model/UI/tests use a pinned upstream LVGL v9.6.0 submodule and distribution SDL2; see [notices](https://github.com/REliasCheng/LVGL-Embedded-GUI-Lab/blob/9f25f939215fe4875e4dbf9a2641c957155ed55d/THIRD_PARTY_NOTICES.md). The build adapter modifies style growth, empty style reads and allocation failure reporting in generated copies. The pinned checkout stays intact. |
| Wireless / IoT | Repository model and host adapter use installed libmosquitto and a local Mosquitto Broker. This is real Host TCP integration, not repository-authored MQTT transport or radio firmware. |
| ARM Linux | Repository userspace code uses Linux PTY and distribution cross tools/QEMU. The excluded vendor BSP, board kernel and RootFS are not credited as delivered work. |
| Robotics | Repository `offline_control/` and `tests_offline/` are separate from the attributed Apache-2.0 GenkiArm/LeRobot subtree; see [notices](https://github.com/REliasCheng/Embodied-Robotics-Arm-Lab/blob/b21e2f47bf82f3fbe623fa2343a8ac768a716173/THIRD_PARTY_NOTICES.md). Fake Bus tests do not execute the third-party motor runtime. |
| STC8, STC89 and BlueBridge | The linked portable cores, policies and SDCC target adapters are the demonstrated units. SDCC is an external tool. Legacy Keil/course/board material is not thereby validated or relicensed. |
| Foundations | Navigational documentation, without a software test claim. Referenced teaching/vendor material needs its own provenance review before reuse. |

An earlier internal rights audit dated 2026-09-30 recorded unresolved redistribution questions for legacy content. This review did **not** re-clear those files or resolve historical Git objects. Recruiter-facing material therefore links precise implementation and tests and makes no blanket license or originality claim about whole repositories. A fresh rights review is a separate governance decision before broader reuse or repackaging.

## Historical review findings from 2026-10-29

Severity applies to the **current technical evidence chain**. A limitation already disclosed accurately is not automatically a defect.

| Severity | Evidence and factual finding | Impact | Disposition / authorization |
| --- | --- | --- | --- |
| P2 | The previous [Profile README](../README.md) provides short project entries and an index, but no single source-grounded interview explanation or fixed-commit reading route. | A reviewer must reconstruct implementation, tests and boundaries across repositories. | Resolved in this PR by the interview evidence and question guide. Profile navigation gains one short link; no external repository change. |
| P2 | Existing README source links use `blob/main/`, while the [evidence index](../data/engineering-evidence.json) records exact SHAs. The links currently resolve because all 14 `main` SHAs still match, but they can drift after a future merge. | A later reader could mistake a moved file for the audited implementation. | Resolved for the new technical materials with immutable `blob/<SHA>/` links. Existing Profile navigation remains as designed; future main movement requires a new audit. |

**P0: 0 · P1: 0 · P2: 2 (both addressed here) · P3: 0.** No current-main/CI mismatch, missing indexed source/test, fabricated hardware claim, or demonstrably false implementation claim was found in the reviewed technical chain. The historical rights question above is explicitly **not** reported as cleared and is not converted into a speculative new P0/P1 technical finding. Physical board, peripheral and motor behavior remain unverified.
