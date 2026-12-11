%global package_speccommit d99ab730d856a847c5d996535f06265e2c2d0d97
%global usver 3.2.12
%global xsver 28
%global xsrel %{xsver}%{?xscount}%{?xshash}
%global package_srccommit v3.2.12

# -*- rpm-spec -*-

Summary: sm - XCP storage managers
Name:    sm
Version: 3.2.12
Release: %{?xsrel}.1.0.scan.1%{?dist}
License: LGPL
URL:  https://github.com/xapi-project/sm
Source0: sm-3.2.12.tar.gz
Source1: update-cgrules.patch
Patch0: ca-403593__dont_log_the_session_ref.patch
Patch1: ca-405381_mpathcount_info_does_not_automatically_refresh_in_xencenter_after_disabling_and_enabling_multipath.patch
Patch2: cp-50026_ensure_mpathcount_runs_after_multipath_deactivate.patch
Patch3: CP-53692-SR-attach-calls-mpathcount-async.patch
Patch4: ca_409231_report_intellicache_stats_with_nbd
Patch5: CA-395221_use_systemd_target_for_gc_enable
Patch6: CA-413209_remove_dangling_reference_to_rawhba
Patch7: ca-414438_defend_against_unexpected_vdi_name_description_contents.patch
Patch8: cp-51633__tidy_up_intellicache_code.patch
Patch9: cp-51843__advertise_sr_caching_on_lvhdoiscsi_and_hba.patch
Patch10: cp-51843__add_unit_tests_for_setup_cache.patch
Patch11: cp-51843__remove_unused_params.patch
Patch12: cp-51843__add_unit_tests_for_remove_cache.patch
Patch13: cp-51843__disable_read-caching_on_block.patch
Patch14: ca_407343_do_not_remove_vhd_parent_in_leaf_gc
Patch15: CA-408452_remove_vhd_parent_if_it_does_not_have_one
Patch16: revert-2979937bbb7
Patch17: CA-408105_add_logging_to__finishInterruptedCoalesceLeaf
Patch18: ca_411163_verify_pv_scsi_ids
Patch19: ca-413899_rescan_lvs_when_activating
Patch20: remove_gc_no_space_flag_when_not_applicable
Patch21: improve_messages_vdi_type_missing
Patch22: cp-309718_lc_moving_average
Patch23: ensure_vdi_is_active_before_relink.patch
Patch24: CP-311969-skip-introduce-and-clean-metadata-for-VDIs.patch
Patch25: CP-312848__idempotent_tapdisk-pause_pause.patch
Patch26: CA-416486_leaf_coalesce_wait_for_GC
Patch27: 0001-CA-420307-Construct-synthetic-page-data-as-byte-arra.patch
Patch28: CA-418775_ensure_size_consistent_for_resize
Patch29: ca-421013_ensure_cbt_refresh_on_supporter
Patch30: CA-420515_handle_errors_in_foreground
Patch31: ca-419706_update_print_calls
Patch32: CA-425974_resolve_device_names_correctly
Patch33: update_hbasr_unittests
Patch34: fix_pfx_sr_probe
Patch35: CA-423293_decode_error_string
Patch36: CP-311724_optimise_tapdisk_from_minor
Patch37: CP-313057_improve_failure_path_speed
Patch38: CA-430138_fix_lvhdohbasr_super_call
Patch39: add_udev_rules_for_purestorage_-_best_practices.patch
Patch40: update_pure_storage_udev_1.patch
Patch41: update_pure_storage_udev_2.patch
Patch42: CA-425972_log_sg_readcap_errors
Patch43: CA-428978_handle_missing_fd_dir
Patch44: CA-431333_drop_stale_relink_journal
Patch45: CP-308587_update_netapp_multipath
Patch46: CA-413325_log_what_lvs_shows_on_failure
Patch47: CA-427749_Improve_SM_cleanup
Patch48: ca-431332_dont_fail_destroy_with_no_sysfs_delete
Patch49: CA-432483_cover_relink_journal_and_lvhdohbasr_load
Patch50: CA-432744_clear_stale_activating_key

%define __python python3

BuildRequires: python3
BuildRequires: python3-devel
BuildRequires: python36-pylint
BuildRequires: python3-coverage
BuildRequires: python36-bitarray
BuildRequires: python3-typing-extensions

# XCP-ng: python36-mock for %%check
BuildRequires: python36-mock

# XCP-ng: gcc must be explicitly required in our build system
BuildRequires: gcc

Requires(post): systemd
Requires(preun): systemd
Requires(postun): systemd
Requires: sm-fairlock = %{version}-%{release}
Requires: xenserver-multipath
Requires(post): xenserver-multipath
Requires: xenserver-lvm2 >= 2.02.180-11.xs+2.0.2
Obsoletes: lvm2-sm-config <= 7:2.02.180-15.xs8
Requires: python36-bitarray
Requires(post): xs-presets >= 1.3
Requires(preun): xs-presets >= 1.3
Requires(postun): xs-presets >= 1.3
Conflicts: kernel < 4.19.19-5.0.0
Conflicts: blktap < 3.55.3
Requires: sg3_utils
Requires: libcgroup-tools
Requires: python3-typing-extensions

Obsoletes: sm-additional-drivers

# XCP-ng patches
# Generated from our sm repository
# git format-patch v3.2.12-28-xcpng..HEAD --no-signature --no-numbered --grep='^chore(ci):' --invert-grep
Patch1001: 0001-Update-xs-sm.service-s-description-for-XCP-ng.patch
Patch1002: 0002-feat-drivers-add-CephFS-and-GlusterFS-drivers.patch
Patch1003: 0003-feat-drivers-add-XFS-driver.patch
Patch1004: 0004-feat-drivers-add-ZFS-driver-to-avoid-losing-VDI-meta.patch
Patch1005: 0005-feat-drivers-add-LinstorSR-driver.patch
Patch1006: 0006-feat-tests-add-unit-tests-concerning-ZFS-close-xcp-n.patch
Patch1007: 0007-Added-SM-Driver-for-MooseFS.patch
Patch1008: 0008-Avoid-usage-of-umount-in-ISOSR-when-legacy_mode-is-u.patch
Patch1009: 0009-MooseFS-SR-uses-now-UUID-subdirs-for-each-SR.patch
Patch1010: 0010-Fix-is_open-call-for-many-drivers-25.patch
Patch1011: 0011-Remove-SR_CACHING-capability-for-many-SR-types-24.patch
Patch1012: 0012-Fix-code-coverage-regarding-MooseFSSR-and-ZFSSR-29.patch
Patch1013: 0013-py3-simple-changes-from-futurize-on-XCP-ng-drivers.patch
Patch1014: 0014-py3-futurize-fix-of-xmlrpc-calls-for-CephFS-GlusterF.patch
Patch1015: 0015-py3-use-of-integer-division-operator.patch
Patch1016: 0016-test_on_slave-allow-to-work-with-SR-using-absolute-P.patch
Patch1017: 0017-py3-switch-interpreter-to-python3.patch
Patch1018: 0018-Support-recent-version-of-coverage-tool.patch
Patch1019: 0019-feat-LinstorSR-import-all-8.2-changes.patch
Patch1020: 0020-feat-LinstorSR-is-now-compatible-with-python-3.patch
Patch1021: 0021-Remove-SR_PROBE-from-ZFS-capabilities-36.patch
Patch1022: 0022-Repair-coverage-to-be-compatible-with-8.3-test-env.patch
Patch1023: 0023-Support-IPv6-in-Ceph-Driver.patch
Patch1024: 0024-lvutil-use-wipefs-not-dd-to-clear-existing-signature.patch
Patch1025: 0025-feat-LargeBlock-introduce-largeblocksr-51.patch
Patch1026: 0026-feat-LVHDSR-add-a-way-to-modify-config-of-LVMs-60.patch
Patch1027: 0027-reflect-upstream-changes-in-our-tests.patch
Patch1028: 0028-Synchronization-with-8.2-LINSTOR-before-a-stable-rel.patch
Patch1029: 0029-fix-LinstorSR-sync-fork-load-daemon-with-http-nbd-tr.patch
Patch1030: 0030-fix-LinstorSR-simplify-_kick_gc-code-using-systemd-s.patch
Patch1031: 0031-fix-LinstorSR-imitate-the-CA-400106-change.patch
Patch1032: 0032-fix-linstorvhdutil-coalesce-helper-returns-the-secto.patch
Patch1033: 0033-Prevent-wrong-mypy-error-regarding-_linstor-member-n.patch
Patch1034: 0034-Fix-many-invalid-escape-sequences.patch
Patch1035: 0035-Fix-many-invalid-escape-sequences-on-regexes.patch
Patch1036: 0036-Fix-override-of-FileSR.attach.patch
Patch1037: 0037-Fix-override-of-BaseISCSISR.detach.patch
Patch1038: 0038-Fix-override-of-VDI.delete-in-many-subclasses.patch
Patch1039: 0039-Fix-override-of-VDI._do_snapshot.patch
Patch1040: 0040-Fix-override-of-VDI.load-in-LVHDVDI-cleanup.py.patch
Patch1041: 0041-Use-a-specific-var-for-NFS-options-in-ISOSR.attach.patch
Patch1042: 0042-Modernize-Lock-class-using-staticmethod-decorator.patch
Patch1043: 0043-Modernize-GC-using-staticmethod-decorator.patch
Patch1044: 0044-Modernize-RefCounter-using-staticmethod-decorator.patch
Patch1045: 0045-Simplify-FakeSMBSR-implementation-remove-member-vars.patch
Patch1046: 0046-Use-for-session-instead-of-for-e.patch
Patch1047: 0047-Fix-util.SRtoXML-calls-in-many-drivers.patch
Patch1048: 0048-Replace-Dict-variable-with-info-in-LVHDSR.patch
Patch1049: 0049-Prevent-mypy-errors-when-a-variable-type-is-changed-.patch
Patch1050: 0050-Prevent-bad-mypy-error-in-TestMultiLUNISCSISR-using-.patch
Patch1051: 0051-Count-correctly-IQN-sessions-during-ISCSISR-attach.patch
Patch1052: 0052-Use-importlib-instead-of-imp-which-is-deprecated-in-.patch
Patch1053: 0053-Replace-deprecated-calls-to-distutils.spawn.find_exe.patch
Patch1054: 0054-Replace-deprecated-calls-to-distutils.util.strtobool.patch
Patch1055: 0055-Fix-_locked_load-calls-compatibility-with-python-3.1.patch
Patch1056: 0056-Use-static-analysis-tool-mypy.patch
Patch1057: 0057-Add-mypy-stubs.patch
Patch1058: 0058-Use-override-everywhere.patch
Patch1059: 0059-Makefile-fix-don-t-execute-precheck-during-installat.patch
Patch1060: 0060-Fix-LVHDSR.load-set-other_conf-in-cond-branch-to-pre.patch
Patch1061: 0061-fix-cleanup.py-protect-LinstorSR-init-against-race-c.patch
Patch1062: 0062-Fix-filter-to-reject-other-device-types-77.patch
Patch1063: 0063-fix-cleanup.py-resize-on-a-primary-host-82.patch
Patch1064: 0064-chore-.github-workflows-use-ubuntu-24.04.patch
Patch1065: 0065-Fix-warns-reported-by-new-github-workflow.patch
Patch1066: 0066-Improve-LinstorSR.py-to-handle-thick-SR-creation-85.patch
Patch1067: 0067-Fix-LINSTOR-satellite-LS_KEEP_RES-regex.patch
Patch1068: 0068-fix-LinstorSR-Correctly-reference-a-variable-excepti.patch
Patch1069: 0069-Fix-GC-hidden-attribute-in-case-of-SIGTERM-signal-87.patch
Patch1070: 0070-fix-LinstorSR-robustify-DB-umount-call.patch
Patch1071: 0071-feat-Linstor-rewrite-linstorhostcall-logic.patch
Patch1072: 0072-feat-linstor-Add-new-debug-log-in-linstorhostcall-67.patch
Patch1073: 0073-fix-linstor-subsequent-fixes-for-linstorhostcall.patch
Patch1074: 0074-Fix-tests-of-CP-51843-add-unit-tests-for-setup_cache.patch
Patch1075: 0075-feat-LinstorSR-improve-DB-volume-robustness.patch
Patch1076: 0076-fix-linstorvolumemanager-robustify-usable-size-gette.patch
Patch1077: 0077-fix-linstorvhdutil-don-t-log-when-get_hosts_attached.patch
Patch1078: 0078-refactor-linstorvhdutil-simplify-linstorhostcall.patch
Patch1079: 0079-fix-linstorvhdutil-call-local-method-when-possible-i.patch
Patch1080: 0080-fix-linstorvhdutil.py-remove-useless-param-on-call_r.patch
Patch1081: 0081-chore-pylintrc-get-rid-of-E1120-errors-for-LINSTOR-u.patch
Patch1082: 0082-fix-linstorvhdutil-support-missing-session-97.patch
Patch1083: 0083-Remove-useless-loadLocked-param-on-vdi-methods-98.patch
Patch1084: 0084-fix-largeblock-redo-VG-activation-using-custom-confi.patch
Patch1085: 0085-Stop-SMGC-service-on-SR-detach-to-prevent-orphaned-s.patch
Patch1086: 0086-fix-linstorvolumemanager-create-local-DB-path-when-r.patch
Patch1087: 0087-feat-linstorvolumemanager-raise-when-empty-device-pa.patch
Patch1088: 0088-fix-linstorvolumemanager-prevent-ops-on-version-mism.patch
Patch1089: 0089-fix-linstor-handle-deleted-volumes-during-UUID-updat.patch
Patch1090: 0090-fix-linstor-don-t-raise-if-volume-cannot-be-deleted-.patch
Patch1091: 0091-fix-linstor-print-DRBDs-open-during-chain-check-in-R.patch
Patch1092: 0092-Use-serial-instead-of-SCSI-ID-for-USB-devices-107.patch
Patch1093: 0093-fix-linstorvolumemanager-fix-typo-106.patch
Patch1094: 0094-fix-linstorvolumemanager-don-t-allow-InUse-volumes-t.patch
Patch1095: 0095-feat-linstor-simplify-get_controller_uri-using-ss-co.patch
Patch1096: 0096-fix-linstor-ignore-unknown-res-to-get-volume-info-12.patch
Patch1097: 0097-feat-linstor-parallelize-SR.scan-cleanup-vhd-util-ca.patch
Patch1098: 0098-fix-cleanup-properly-handle-FileSR-exception-for-sla.patch
Patch1099: 0099-Ensure-DRBD-sync-before-resizing-volumes-in-thick-co.patch
Patch1100: 0100-fix-LVMSR-deactivate-unused-LVM-snap-base-before-del.patch
Patch1101: 0101-fix-SR-add-missing-mypy-annotations.patch
Patch1102: 0102-refactor-vhdutil-move-LOCK_TYPE_SR-from-vhdutil.py-t.patch
Patch1103: 0103-refactor-sm-move-all-VDI-types-in-a-new-module-vdity.patch
Patch1104: 0104-refactor-sm-move-all-vhdutil.FILE_EXTN-helpers-in-vd.patch
Patch1105: 0105-feat-VdiType-add-an-helper-to-test-cow-images.patch
Patch1106: 0106-refactor-cleanup.py-rename-DB_VHD_PARENT-to-DB_VDI_P.patch
Patch1107: 0107-refactor-cleanup.py-rename-DB_VHD_BLOCKS-to-DB_VDI_B.patch
Patch1108: 0108-refactor-cleanup.py-rename-getVHDBlocks-to-getVDIBlo.patch
Patch1109: 0109-refactor-cleanup.py-rename-_sizeVHD-and-getter-to-_s.patch
Patch1110: 0110-fix-cleanup.py-always-use-vdi_type-to-display-info.patch
Patch1111: 0111-refactor-cleanup.py-rename-vhdSize-to-coalescedSize-.patch
Patch1112: 0112-refactor-cleanup.py-use-allocated_size-var-for-getAl.patch
Patch1113: 0113-refactor-cleanup.py-rename-coalesceVHD-helpers-to-co.patch
Patch1114: 0114-Remove-dead-code-in-VDI.py-VDIMetadataSize-class.patch
Patch1115: 0115-fix-EXTSR-change-ext3-doc-references-to-ext4.patch
Patch1116: 0116-refactor-LVHDSR-rename-to-LVMSR.patch
Patch1117: 0117-refactor-LVHDo-SR-rename-to-LVMo-SR.patch
Patch1118: 0118-fix-on_slave.py-is_open-must-use-lvm-SR-type-due-to-.patch
Patch1119: 0119-refactor-constants.py-move-VG_LOCATION-VG_PREFIX-and.patch
Patch1120: 0120-fix-test_blktap2.py-replace-phy-VDI-with-raw-VDI.patch
Patch1121: 0121-feat-cleanup.py-always-print-type-in-VDI.__str__.patch
Patch1122: 0122-Add-CowUtil-class.patch
Patch1123: 0123-fix-linstor-handle-correctly-type-with-multi-cow-uti.patch
Patch1124: 0124-Support-image-format-param-during-VDI-creation.patch
Patch1125: 0125-Always-store-image-format-in-sm-config.patch
Patch1126: 0126-fix-linstorvolumemanager-report-unexpected-DRBD-devi.patch
Patch1127: 0127-feat-SR-add-QCOW2-image-format-backend-not-implement.patch
Patch1128: 0128-feat-LinstorSR-prohibit-QCOW2.patch
Patch1129: 0129-feat-SR-add-a-supported-image-format-list-defined-by.patch
Patch1130: 0130-refactor-FileSR-remove-PARAM_XXX-constants.patch
Patch1131: 0131-refactor-vhdutil-rename-_convertAllocatedSizeToBytes.patch
Patch1132: 0132-refactor-FileSR-rename-_find_path_with_retries.patch
Patch1133: 0133-refactor-lvmcowutil-use-a-func-to-get-resize-journal.patch
Patch1134: 0134-refactor-linstor-use-a-volume-size-var-in-compute_vo.patch
Patch1135: 0135-refactor-FileSR-simplify-VDI.load-code-from-path.patch
Patch1136: 0136-feat-qcow2-Add-QCOW2-support.patch
Patch1137: 0137-feat-qcow2-Add-coalesce-with-call-to-tapdisk.patch
Patch1138: 0138-feat-qcow2-Add-qcow2helper.patch
Patch1139: 0139-fix-MooseFSSR-type-hint-fix.patch
Patch1140: 0140-feat-qcow2-Remove-limitation-on-blocksize.patch
Patch1141: 0141-fix-coalesce-Big-vhd-blocks-cause-exception.patch
Patch1142: 0142-feat-qcow2_helper-support-extended_l2-feature.patch
Patch1143: 0143-fix-qcow2-fix-mirror-for-migration.patch
Patch1144: 0144-fix-qcow2-Use-measure-to-compute-overhead-in-qcow2.patch
Patch1145: 0145-fix-qcow2-Make-getDefaultPreallocationSizeVirt-retur.patch
Patch1146: 0146-Add-missing-image-format-attr-on-snap-VDIs-113.patch
Patch1147: 0147-Fix-vdi_type-and-image_format-for-udevSR.patch
Patch1148: 0148-Fix-cbtlog-on-FileSR.patch
Patch1149: 0149-fix-qcow2-Set-the-max-size-to-be-under-16TiB.patch
Patch1150: 0150-fix-LVMSR-activate-chain-for-QCOW2-resize.patch
Patch1151: 0151-Fix-qcow2util-fix-exception-handling-in-coalesceOnli.patch
Patch1152: 0152-feat-use-preferred-image-formats-as-a-list.patch
Patch1153: 0153-fix-cleanup-online-coalesce-would-crash.patch
Patch1154: 0154-fix-linstor-add-backward-compatibility-for-getInfo.patch
Patch1155: 0155-fix-linstor-add-backward-compatibility-for-manager-p.patch
Patch1156: 0156-fix-LVMSR-scan-with-cbt_metadata.patch
Patch1157: 0157-feat-qcow2-live-leaf-coalesce.patch
Patch1158: 0158-fix-qcow2-online-coalesce-on-LVMSR.patch
Patch1159: 0159-fix-cleanup-fix-for-live-leaf-coalesce.patch
Patch1160: 0160-fix-LVMSR-added-a-missing-call-to-_setType.patch
Patch1161: 0161-fix-linstor-don-t-load-VDIs-during-VDI.deactivate-ca.patch
Patch1162: 0162-fix-linstor-ensure-journaler-is-created-in-a-lock-co.patch
Patch1163: 0163-feat-linstor-use-client-when-possible-to-construct-j.patch
Patch1164: 0164-fix-cleanup-check-earlier-for-chain-attached-on-seve.patch
Patch1165: 0165-fix-linstor-abort-GC-for-slave-if-VHD-chain-is-open-.patch
Patch1166: 0166-refactor-merge-timeout-and-timeout_call-functions-13.patch
Patch1167: 0167-fix-qcow2-verify-and-limit-raw-snapshot-size-147.patch
Patch1168: 0168-fix-qcow2-read-FileSR-allocated-size-only-when-neede.patch
Patch1169: 0169-fix-linstor-use-quotes-on-linstor-type-annotations-1.patch
Patch1170: 0170-fix-RAWVDI-define-vdi_type-for-RAWVDI-151.patch
Patch1171: 0171-Add-IO-import-in-sm_typing-152.patch
Patch1172: 0172-fix-display-image-format-as-its-string-value-in-erro.patch
Patch1173: 0173-fix-LVMSR-set-QCOW2-chain-RW-from-the-master-on-vdi_.patch
Patch1174: 0174-fix-blktap2-retry-host-key-tag-removal-on-XAPI-HTTP-.patch
Patch1175: 0175-fix-ISCSi-fix-race-condition-on-ISCSI-operations-131.patch
Patch1176: 0176-fix-linstor-explicitly-notifies-a-missing-res-def-15.patch
Patch1177: 0177-fix-linstor-handle-RAW-type-in-compute_volume_size-1.patch
Patch1178: 0178-fix-linstor-deal-with-missing-group-during-SR-creati.patch
Patch1179: 0179-fix-qcow2util-removed-some-dead-code-153.patch
Patch1180: 0180-fix-leaf-would-not-be-paused-for-undo-with-QCOW2-162.patch
Patch1181: 0181-fix-do-not-make-base-copy-RO-for-QCOW2-162.patch
Patch1182: 0182-feat-linstor-backup-DB-on-major-ops-and-regularly-on.patch
Patch1183: 0183-fix-qcow2-reduce-QCowUtil-verbosity-165.patch
Patch1184: 0184-fix-LVMSR-correct-CBT-log-deletion-on-slave-164.patch
Patch1185: 0185-fix-sm-robustify-XAPI-session-usage-129.patch
Patch1186: 0186-fix-cleanup-handle-interrupted-QCOW2-leaf-coalesce-1.patch
Patch1187: 0187-fix-qcow2util-handle-abort-in-online-coalesce-167.patch
Patch1188: 0188-feat-linstor-handle-ENODATA-errors-with-linstor-VDIs.patch
Patch1189: 0189-LVMSR-convert-refvdi-returned-by-get_snapshot_of-to-.patch
Patch1190: 0190-doc-linstor-fix-wrong-comments-on-_call_local_method.patch
Patch1191: 0191-fix-linstor-wrong-handling-of-timeout-on-LINSTOR-HA-.patch
Patch1192: 0192-fix-linstor-health-check-helper-broken-due-to-API-ch.patch
Patch1193: 0193-fix-ZFSSR-add-missing-capabilities-in-ZFS-SR-driver-.patch
Patch1194: 0194-fix-linstor-improve-ss-command-speed-184.patch
Patch1195: 0195-fix-LVMSR-isMaster-wasn-t-always-set-173.patch
Patch1196: 0196-fix-linstor-don-t-remove-diskless-resource-if-it-s-s.patch
Patch1197: 0197-fix-LVMSR-don-t-undo-journals-on-nop-loads-194.patch
Patch1198: 0198-fix-cleanup-catch-exception-to-clean-up-the-running-.patch
Patch1199: 0199-fix-FileSR-relink-CBT-chain-when-deleting-a-cbt_meta.patch
Patch1200: 0200-fix-linstor-check-and-getParent-from-linstor-manager.patch
Patch1201: 0201-fix-linstor-raise-when-node-of-interface-is-not-foun.patch
Patch1202: 0202-resetvdis.py-get-static-list-of-sm_config-items-188.patch
Patch1203: 0203-feat-linstor-set-a-max_workers-for-linstor-scan-185.patch
Patch1204: 0204-fix-qcow2util-handle-undefined-before-job-started-17.patch
Patch1205: 0205-feat-qcow2util-Support-Qcow2-subclusters-170.patch
Patch1206: 0206-fix-linstor-retry-build-volumes-on-manager-instantia.patch
Patch1207: 0207-fix-FileSR-fix-the-error-message-of-reset_leaf-205.patch
Patch1208: 0208-feat-linstor-disable-controller-managed-automatic-DB.patch
Patch1209: 0209-fix-linstor-add-missing-capability-to-Linstor-SR-201.patch
Patch1210: 0210-fix-lvmcowutil-don-t-crash-when-LV-disappears-in-get.patch
Patch1211: 0211-refactor-linstor-add-GC-volume-deletion-helper-161.patch
Patch1212: 0212-feat-linstor-add-counter-to-GC-volume-deletion-prefi.patch
Patch1213: 0213-fix-linstor-handle-non-existing-volumes-when-updatin.patch
Patch1214: 0214-fix-linstor-handle-volume-creation-failure-in-clone-.patch
Patch1215: 0215-fix-systemd-use-OnCalendar-for-SR-health-check-timer.patch
Patch1216: 0216-fix-cleanup-untag-relinking-on-leaves-moved-during-c.patch
Patch1217: 0217-fix-linstor-stop-retrying-volume-creation-when-clean.patch
Patch1218: 0218-fix-LVMSR-fix-the-error-message-of-reset_leaf-218.patch
Patch1219: 0219-fix-linstor-don-t-abort-GC-when-running-on-local-hos.patch
Patch1220: 0220-fix-linstor-keep-DB-backups-out-of-DB-mountpoint-rob.patch
Patch1221: 0221-perf-linstor-get-the-SR-s-VDI-uuids-in-one-XAPI-call.patch
Patch1222: 0222-perf-linstor-don-t-query-the-disconnected-hosts-on-V.patch
Patch1223: 0223-feat-linstor-cache-COW-image-info-in-the-LINSTOR-KV-.patch
Patch1224: 0224-perf-linstor-load-the-image-info-without-a-thread-po.patch
Patch1225: 0225-fix-linstor-allow-marking-the-KV-cache-as-dirty.patch
Patch1226: 0226-fix-linstor-check-the-image-parent-of-each-child-bef.patch
Patch1227: 0227-test-linstor-adapt-the-KV-cache-tests-to-the-rebased.patch

%description
This package contains storage backends used in XCP

%prep
%autosetup -p1

%build
make
make -C misc/fairlock

%install
make -C misc/fairlock install DESTDIR=%{buildroot}
make install DESTDIR=%{buildroot}
mkdir -p %{buildroot}%{_datadir}/%{name}/
install -m 400 %SOURCE1 %{buildroot}%{_datadir}/%{name}/

# Mark processes that should be moved to the data path
%triggerin -- libcgroup-tools
# Do not apply patch if it was already applied
if ! patch --dry-run -RsN -d / -p1 < %{_datadir}/%{name}/update-cgrules.patch >/dev/null; then
    # Apply patch. Output NOT redirected to /dev/null so that error messages are displayed
    if ! patch -tsN -r - -d / -p1 < %{_datadir}/%{name}/update-cgrules.patch; then
        echo "Error: failed to apply patch:"
        cat %{_datadir}/%{name}/update-cgrules.patch
        false
    fi
fi

%pre
# Remove sm-multipath on install or upgrade, to ensure it goes
[ ! -x /sbin/chkconfig ] || chkconfig --del sm-multipath || :

%post
%systemd_post make-dummy-sr.service
%systemd_post mpcount.service
%systemd_post sm-mpath-root.service
%systemd_post xs-sm.service
%systemd_post storage-init.service
%systemd_post usb-scan.socket
%systemd_post mpathcount.socket
%systemd_post sr_health_check.timer
%systemd_post sr_health_check.service

# On upgrade, migrate from the old statefile to the new statefile so that
# storage is not reinitialized.
if [ $1 -gt 1 ] ; then
    grep -q ^success /etc/firstboot.d/state/10-prepare-storage 2>/dev/null && touch /var/lib/misc/ran-storage-init || :
fi

rm -f /etc/lvm/cache/.cache
touch /etc/lvm/cache/.cache

# We try to be "update-alternatives" ready.
# If a file exists and it is not a symlink we back it up
if [ -e /etc/multipath.conf -a ! -h /etc/multipath.conf ]; then
   mv -f /etc/multipath.conf /etc/multipath.conf.$(date +%F_%T)
fi
update-alternatives --install /etc/multipath.conf multipath.conf /etc/multipath.xenserver/multipath.conf 90

systemctl enable sr_health_check.timer
systemctl start sr_health_check.timer

# XCP-ng: enable linstor-monitor by default.
# However it won't start without linstor-controller.service
systemctl enable linstor-monitor.service

# XCP-ng: We must reload the multipathd configuration without restarting the service to prevent
# the opening of /dev/drbdXXXX volumes. Otherwise if multipathd opens a DRBD volume,
# it blocks its access to other hosts.
# This command is also important if our multipath conf is modified for other drivers.
if [ $1 -gt 1 ]; then
    multipathd reconfigure
fi

%preun
%systemd_preun make-dummy-sr.service
%systemd_preun mpcount.service
%systemd_preun sm-mpath-root.service
%systemd_preun xs-sm.service
%systemd_preun storage-init.service
%systemd_preun usb-scan.socket
%systemd_preun mpathcount.socket
%systemd_preun sr_health_check.timer
%systemd_preun sr_health_check.service
# Remove sm-multipath on upgrade or uninstall, to ensure it goes
[ ! -x /sbin/chkconfig ] || chkconfig --del sm-multipath || :
# only remove in case of erase (but not at upgrade)
if [ $1 -eq 0 ] ; then
    update-alternatives --remove multipath.conf /etc/multipath.xenserver/multipath.conf
fi

# XCP-ng
%systemd_preun linstor-monitor.service

exit 0

%postun
%systemd_postun make-dummy-sr.service
%systemd_postun mpcount.service
%systemd_postun sm-mpath-root.service
%systemd_postun xs-sm.service
%systemd_postun storage-init.service
%systemd_postun sr_health_check.timer
%systemd_postun sr_health_check.service

# XCP-ng
%systemd_postun linstor-monitor.service

%check
tests/run_python_unittests.sh
cp .coverage %{buildroot}
cp coverage.xml %{buildroot}
cp -r htmlcov %{buildroot}/htmlcov

%files
%defattr(-,root,root,-)
/etc/udev/scripts/xs-mpath-scsidev.sh
/etc/xapi.d/plugins/coalesce-leaf
/etc/xapi.d/plugins/lvhd-thin
/etc/xapi.d/plugins/nfs-on-slave
/etc/xapi.d/plugins/on-slave
/etc/xapi.d/plugins/on-master
/etc/xapi.d/plugins/tapdisk-pause
/etc/xapi.d/plugins/testing-hooks
/etc/xapi.d/plugins/intellicache-clean
/etc/xapi.d/plugins/trim
/etc/xapi.d/xapi-pre-shutdown/*
/etc/xensource/master.d/02-vhdcleanup
/opt/xensource/bin/blktap2
/opt/xensource/bin/tapdisk-cache-stats
/opt/xensource/debug/tp
/opt/xensource/libexec/check-device-sharing
/opt/xensource/libexec/dcopy
/opt/xensource/libexec/local-device-change
/opt/xensource/libexec/make-dummy-sr
/opt/xensource/libexec/usb_change
/opt/xensource/libexec/kickpipe
/opt/xensource/libexec/set-iscsi-initiator
/opt/xensource/libexec/storage-init
/opt/xensource/sm/DummySR
/opt/xensource/sm/DummySR.py
/opt/xensource/sm/EXTSR
/opt/xensource/sm/EXTSR.py
/opt/xensource/sm/FileSR
/opt/xensource/sm/FileSR.py
/opt/xensource/sm/HBASR
/opt/xensource/sm/HBASR.py
/opt/xensource/sm/ISCSISR
/opt/xensource/sm/RawISCSISR.py
/opt/xensource/sm/BaseISCSI.py
/opt/xensource/sm/ISOSR
/opt/xensource/sm/ISOSR.py
/opt/xensource/sm/LUNperVDI.py
/opt/xensource/sm/LVMSR.py
/opt/xensource/sm/LVMoHBASR.py
/opt/xensource/sm/LVMoISCSISR.py
/opt/xensource/sm/LVMoFCoESR.py
/opt/xensource/sm/LVMSR
/opt/xensource/sm/LVMoHBASR
/opt/xensource/sm/LVMoISCSISR
/opt/xensource/sm/LVMoFCoESR
/opt/xensource/sm/NFSSR
/opt/xensource/sm/NFSSR.py
/opt/xensource/sm/SMBSR
/opt/xensource/sm/SMBSR.py
/opt/xensource/sm/SHMSR.py
/opt/xensource/sm/SR.py
/opt/xensource/sm/SRCommand.py
/opt/xensource/sm/VDI.py
/opt/xensource/sm/XE_SR_ERRORCODES.xml
/opt/xensource/sm/blktap2.py
/opt/xensource/sm/cleanup.py
/opt/xensource/sm/cowutil.py
/opt/xensource/sm/devscan.py
/opt/xensource/sm/fjournaler.py
/opt/xensource/sm/flock.py
/opt/xensource/sm/ipc.py
/opt/xensource/sm/iscsilib.py
/opt/xensource/sm/fcoelib.py
/opt/xensource/sm/journaler.py
/opt/xensource/sm/lcache.py
/opt/xensource/sm/lock.py
/opt/xensource/sm/lock_queue.py
/opt/xensource/sm/lvmcowutil.py
/opt/xensource/sm/lvmanager.py
/opt/xensource/sm/lvmcache.py
/opt/xensource/sm/lvutil.py
/opt/xensource/sm/metadata.py
/opt/xensource/sm/srmetadata.py
/opt/xensource/sm/mpath_cli.py
/opt/xensource/sm/mpath_dmp.py
/opt/xensource/sm/mpath_null.py
/opt/xensource/sm/mpathcount.py
/opt/xensource/sm/mpathutil.py
/opt/xensource/sm/nfs.py
/opt/xensource/sm/refcounter.py
/opt/xensource/sm/resetvdis.py
/opt/xensource/sm/scsiutil.py
/opt/xensource/sm/scsi_host_rescan.py
/opt/xensource/sm/sysdevice.py
/opt/xensource/sm/udevSR
/opt/xensource/sm/udevSR.py
/opt/xensource/sm/util.py
/opt/xensource/sm/cifutils.py
/opt/xensource/sm/verifyVDIsOnSR.py
/opt/xensource/sm/vhdutil.py
/opt/xensource/sm/qcow2util.py
/opt/xensource/sm/vditype.py
/opt/xensource/sm/trim_util.py
/opt/xensource/sm/xs_errors.py
/opt/xensource/sm/wwid_conf.py
/opt/xensource/sm/pluginutil.py
/opt/xensource/sm/constants.py
/opt/xensource/sm/cbtutil.py
/opt/xensource/sm/multipath-root-setup
/opt/xensource/sm/sr_health_check.py
%dir /opt/xensource/sm/plugins
/opt/xensource/sm/plugins/__init__.py*
/sbin/mpathutil
/etc/rc.d/init.d/sm-multipath
%{_unitdir}/make-dummy-sr.service
%{_unitdir}/xs-sm.service
%{_unitdir}/sm-mpath-root.service
%{_unitdir}/usb-scan.service
%{_unitdir}/usb-scan.socket
%{_unitdir}/mpathcount.service
%{_unitdir}/mpathcount.socket
%{_unitdir}/storage-init.service
%{_unitdir}/sr_health_check.timer
%{_unitdir}/sr_health_check.service
%{_unitdir}/SMGC@.service
%config /etc/udev/rules.d/65-multipath.rules
%config /etc/udev/rules.d/55-xs-mpath-scsidev.rules
%config /etc/udev/rules.d/58-xapi.rules
%config /etc/multipath.xenserver/multipath.conf
%dir /etc/multipath/conf.d
%config(noreplace) /etc/multipath/conf.d/custom.conf
%config /etc/udev/rules.d/69-dm-lvm-metad.rules
%config /etc/logrotate.d/SMlog
%config /etc/udev/rules.d/57-usb.rules
%config /etc/udev/rules.d/99-purestorage.rules
%doc CONTRIB LICENSE MAINTAINERS README.md
%{_datadir}/%{name}/update-cgrules.patch
# XCP-ng
/etc/systemd/system/drbd-reactor.service.d/override.conf
/etc/systemd/system/linstor-satellite.service.d/override.conf
/etc/systemd/system/var-lib-linstor.service
/etc/xapi.d/plugins/linstor-manager
/opt/xensource/bin/linstor-kv-tool
/opt/xensource/libexec/fork-log-daemon
/opt/xensource/libexec/linstor-monitord
/opt/xensource/libexec/safe-umount
/opt/xensource/libexec/qcow2_helper
/opt/xensource/sm/CephFSSR
/opt/xensource/sm/CephFSSR.py
/opt/xensource/sm/GlusterFSSR
/opt/xensource/sm/GlusterFSSR.py
/opt/xensource/sm/linstorjournaler.py
/opt/xensource/sm/LinstorSR
/opt/xensource/sm/LinstorSR.py
/opt/xensource/sm/linstorcowutil.py
/opt/xensource/sm/linstorvolumemanager.py
/opt/xensource/sm/MooseFSSR
/opt/xensource/sm/MooseFSSR.py
/opt/xensource/sm/XFSSR
/opt/xensource/sm/XFSSR.py
/opt/xensource/sm/ZFSSR
/opt/xensource/sm/ZFSSR.py
/opt/xensource/sm/LargeBlockSR
/opt/xensource/sm/LargeBlockSR.py
%{_unitdir}/linstor-monitor.service
%{python3_sitelib}/__pycache__/sm_typing*pyc
%{python3_sitelib}/sm_typing.py

%package testresults
Summary:  test results for SM package

%description testresults
The package contains the build time test results for the SM package

%files testresults
/.coverage
/coverage.xml
/htmlcov

%package test-plugins
Summary:  System test fake key lookup plugin

%description test-plugins
The package contains a fake key lookup plugin for system tests

%files test-plugins
/opt/xensource/sm/plugins/keymanagerutil.py*

%package fairlock
Summary: Fair locking subsystem

%description fairlock
This package provides the fair locking subsystem using by the Storage
Manager and some other packages

%files fairlock
%{python3_sitelib}/__pycache__/fairlock*pyc
%{python3_sitelib}/fairlock.py
%{_unitdir}/fairlock@.service
%{_libexecdir}/fairlock

%post fairlock
## On upgrade, shut down existing lock services so new ones will
## be started. There should be no locks held during upgrade operations
## so this is safe.
if [ $1 -gt 1 ];
then
    # echo "Workaround for late reload of unit file on package upgrade (RHBZ/#1614751)"
    %{_bindir}/systemctl daemon-reload > /dev/null 2>&1 || :

    /usr/bin/systemctl list-units fairlock@* --all --no-legend --plain | /usr/bin/cut -d' ' -f1 | while read service;
    do
        /usr/bin/systemctl stop "$service"
    done
fi

%changelog
* Fri Dec 11 2026 Damien Thenot <damien.thenot@vates.tech> - 3.2.12-28.1.0.scan.1
- Add new patches:
  - 0221-perf-linstor-get-the-SR-s-VDI-uuids-in-one-XAPI-call.patch
  - 0222-perf-linstor-don-t-query-the-disconnected-hosts-on-V.patch
  - 0223-feat-linstor-cache-COW-image-info-in-the-LINSTOR-KV-.patch
  - 0224-perf-linstor-load-the-image-info-without-a-thread-po.patch
  - 0225-fix-linstor-allow-marking-the-KV-cache-as-dirty.patch
  - 0226-fix-linstor-check-the-image-parent-of-each-child-bef.patch
  - 0227-test-linstor-adapt-the-KV-cache-tests-to-the-rebased.patch

* Thu Dec 10 2026 Ronan Abhamon <ronan.abhamon@vates.tech> - 3.2.12-28.1
- Rebase on 3.2.12-28
- Sync patches with our latest 3.2.12-8.3 branch
- Add new patches:
  - 0207-fix-FileSR-fix-the-error-message-of-reset_leaf-205.patch
  - 0208-feat-linstor-disable-controller-managed-automatic-DB.patch
  - 0209-fix-linstor-add-missing-capability-to-Linstor-SR-201.patch
  - 0210-fix-lvmcowutil-don-t-crash-when-LV-disappears-in-get.patch
  - 0211-refactor-linstor-add-GC-volume-deletion-helper-161.patch
  - 0212-feat-linstor-add-counter-to-GC-volume-deletion-prefi.patch
  - 0213-fix-linstor-handle-non-existing-volumes-when-updatin.patch
  - 0214-fix-linstor-handle-volume-creation-failure-in-clone-.patch
  - 0215-fix-systemd-use-OnCalendar-for-SR-health-check-timer.patch
  - 0216-fix-cleanup-untag-relinking-on-leaves-moved-during-c.patch
  - 0217-fix-linstor-stop-retrying-volume-creation-when-clean.patch
  - 0218-fix-LVMSR-fix-the-error-message-of-reset_leaf-218.patch
  - 0219-fix-linstor-don-t-abort-GC-when-running-on-local-hos.patch
  - 0220-fix-linstor-keep-DB-backups-out-of-DB-mountpoint-rob.patch
- *** Upstream changelog ***
  * Tue Oct 27 2026 Mark Syms <mark.syms@citrix.com> - 3.2.12-28
  - CA-432744: clear a stale activating key on writable activate
  * Mon Oct 19 2026 Mark Syms <mark.syms@citrix.com> - 3.2.12-27
  - Build fixes
  * Wed Oct 14 2026 Mark Syms <mark.syms@citrix.com> - 3.2.12-26
  - CA-430138: fix LVHDoHBASR.load() TypeError under dynamic module loading
  - CA-431333: drop the relink journal when the relink is abandoned
  - CA-431332: dont fail destroy when there is no sysfs delete

* Fri Nov 13 2026 Ronan Abhamon <ronan.abhamon@vates.tech> - 3.2.12-25.3
- Add new patches:
  - 0194-fix-linstor-improve-ss-command-speed-184.patch
  - 0195-fix-LVMSR-isMaster-wasn-t-always-set-173.patch
  - 0196-fix-linstor-don-t-remove-diskless-resource-if-it-s-s.patch
  - 0197-fix-LVMSR-don-t-undo-journals-on-nop-loads-194.patch
  - 0198-fix-cleanup-catch-exception-to-clean-up-the-running-.patch
  - 0199-fix-FileSR-relink-CBT-chain-when-deleting-a-cbt_meta.patch
  - 0200-fix-linstor-check-and-getParent-from-linstor-manager.patch
  - 0201-fix-linstor-raise-when-node-of-interface-is-not-foun.patch
  - 0202-resetvdis.py-get-static-list-of-sm_config-items-188.patch
  - 0203-feat-linstor-set-a-max_workers-for-linstor-scan-185.patch
  - 0204-fix-qcow2util-handle-undefined-before-job-started-17.patch
  - 0205-feat-qcow2util-Support-Qcow2-subclusters-170.patch
  - 0206-fix-linstor-retry-build-volumes-on-manager-instantia.patch

* Fri Oct 16 2026 Ronan Abhamon <ronan.abhamon@vates.tech> - 3.2.12-25.2
- Add new patches:
  - 0190-doc-linstor-fix-wrong-comments-on-_call_local_method.patch
  - 0191-fix-linstor-wrong-handling-of-timeout-on-LINSTOR-HA-.patch
  - 0192-fix-linstor-health-check-helper-broken-due-to-API-ch.patch
  - 0193-fix-ZFSSR-add-missing-capabilities-in-ZFS-SR-driver-.patch

* Fri Sep 25 2026 Damien Thenot <damien.thenot@vates.tech> - 3.2.12-25.1
- Rebase on 3.2.12-25
- Sync patches with our latest 3.2.12-8.3 branch
- Add python3-typing-extensions as requirement to import `Literal` helper
- Add new patches:
  - 0174-fix-blktap2-retry-host-key-tag-removal-on-XAPI-HTTP-.patch
  - 0175-fix-ISCSi-fix-race-condition-on-ISCSI-operations-131.patch
  - 0176-fix-linstor-explicitly-notifies-a-missing-res-def-15.patch
  - 0177-fix-linstor-handle-RAW-type-in-compute_volume_size-1.patch
  - 0178-fix-linstor-deal-with-missing-group-during-SR-creati.patch
  - 0179-fix-qcow2util-removed-some-dead-code-153.patch
  - 0180-fix-leaf-would-not-be-paused-for-undo-with-QCOW2-162.patch
  - 0181-fix-do-not-make-base-copy-RO-for-QCOW2-162.patch
  - 0182-feat-linstor-backup-DB-on-major-ops-and-regularly-on.patch
  - 0183-fix-qcow2-reduce-QCowUtil-verbosity-165.patch
  - 0184-fix-LVMSR-correct-CBT-log-deletion-on-slave-164.patch
  - 0185-fix-sm-robustify-XAPI-session-usage-129.patch
  - 0186-fix-cleanup-handle-interrupted-QCOW2-leaf-coalesce-1.patch
  - 0187-fix-qcow2util-handle-abort-in-online-coalesce-167.patch
  - 0188-feat-linstor-handle-ENODATA-errors-with-linstor-VDIs.patch
  - 0189-LVMSR-convert-refvdi-returned-by-get_snapshot_of-to-.patch
- *** Upstream changelog ***
  * Wed Jun 24 2026 Mark Syms <mark.syms@citrix.com> - 3.2.12-25
  - CA-428978: handle missing fd dir in proc
  * Wed Jun 10 2026 Mark Syms <mark.syms@citrix.com> - 3.2.12-24
  - CP-313057: try to fail faster if an SR filesystem is unavailable

* Mon Aug 24 2026 Damien Thenot <damien.thenot@vates.tech> - 3.2.12-23.5
- Add new patches:
  - 0167-fix-display-image-format-as-its-string-value-in-erro.patch
  - 0168-fix-LVMSR-set-QCOW2-chain-RW-from-the-master-on-vdi_.patch

* Thu Aug 13 2026 Alexandre Sollier <alexandre.sollier@vates.tech> - 3.2.12-23.4
- Add new patches:
  - 0165-fix-RAWVDI-define-vdi_type-for-RAWVDI-151.patch
  - 0166-Add-IO-import-in-sm_typing-152.patch
- Removed patches:
  - 0153-feat-qcow2_helper-Added-a-scan-command-to-qcow2_help.patch
- Updated patches:
  - 0154-fix-cleanup-fix-for-live-leaf-coalesce.patch

* Tue Aug 04 2026 Gaëtan Lehmann <gaetan.lehmann@vates.tech> - 3.2.12-23.3
- Rebuild against OpenSSL 3.0

* Mon Aug 03 2026 Ronan Abhamon <ronan.abhamon@vates.tech> - 3.2.12-23.2
- Add 0164-fix-linstor-use-quotes-on-linstor-type-annotations-1.patch

* Mon Jul 13 2026 Damien Thenot <damien.thenot@vates.tech> - 3.2.12-23.1
- Rebase on 3.2.12-23
- Sync patches with our latest 3.2.12-8.3 branch
- Add new patches:
  - 0151-feat-qcow2-live-leaf-coalesce.patch
  - 0152-fix-qcow2-online-coalesce-on-LVMSR.patch
  - 0153-feat-qcow2_helper-Added-a-scan-command-to-qcow2_help.patch
  - 0154-fix-cleanup-fix-for-live-leaf-coalesce.patch
  - 0155-fix-LVMSR-added-a-missing-call-to-_setType.patch
  - 0156-fix-linstor-don-t-load-VDIs-during-VDI.deactivate-ca.patch
  - 0157-fix-linstor-ensure-journaler-is-created-in-a-lock-co.patch
  - 0158-feat-linstor-use-client-when-possible-to-construct-j.patch
  - 0159-fix-cleanup-check-earlier-for-chain-attached-on-seve.patch
  - 0160-fix-linstor-abort-GC-for-slave-if-VHD-chain-is-open-.patch
  - 0161-refactor-merge-timeout-and-timeout_call-functions-13.patch
  - 0162-fix-qcow2-verify-and-limit-raw-snapshot-size-147.patch
  - 0163-fix-qcow2-read-FileSR-allocated-size-only-when-neede.patch
- Removed patches:
  - 0101-feat-linstor-backup-on-major-ops-and-regularly-on-ch.patch
- *** Upstream changelog ***
  * Fri May 29 2026 Mark Syms <mark.syms@citrix.com> - 3.2.12-23
  - CA-427749 Improve SM cleanup to remove additional keys
  - CP-312848: allow tapdisk-pause.Pause to be idempotent when safe
  * Tue May 19 2026 Mark Syms <mark.syms@citrix.com> - 3.2.12-22
  - CP-312772: add SR probe support for scini devices

* Tue May 26 2026 Ronan Abhamon <ronan.abhamon@vates.tech> - 3.2.12-21.1
- Rebase on 3.2.12-21
- Remove patches merged upstream:
  - 0095-fix-cleanup-ensure-VDI-is-active-before-relink-119.patch
- Add new patches:
  - 0101-feat-linstor-backup-on-major-ops-and-regularly-on-ch.patch
  - 0102-fix-SR-add-missing-mypy-annotations.patch
  - 0130-feat-SR-add-a-supported-image-format-list-defined-by.patch
- *** Upstream changelog ***
  * Tue Apr 07 2026 Mark Syms <mark.syms@citrix.com> - 3.2.12-21
  - CA-425972: log sg_readcap errors
  - CA-425974: resolve device names correctly
  * Tue Mar 31 2026 Mark Syms <mark.syms@citrix.com> - 3.2.12-20
  - CP-311969: skip introduce and clean metadata for VDIs missing in Xapi and SR
  * Wed Mar 04 2026 Mark Syms <mark.syms@citrix.com> - 3.2.12-19
  - CA-424060 Fix sm-fairlock post-install script
  - CP-311724: find tapdisk process from filesystem.
  * Tue Feb 17 2026 Mark Syms <mark.syms@citrix.com> - 3.2.12-18
  - CA-422719 Backport "ensure VDI is active before relink"
  - CA-423293: decode stderr string before logging

* Wed May 13 2026 Anthoine Bourgeois <anthoine.bourgeois@vates.tech> - 3.2.12-17.9
- Fix VDIs scan with CBT that trigger 'list index out of range' exception on SMAPI code

* Wed May 06 2026 Ronan Abhamon <ronan.abhamon@vates.tech> - 3.2.12-17.8
- Add 0147-fix-linstor-add-backward-compatibility-for-getInfo.patch
- Add 0148-fix-linstor-add-backward-compatibility-for-manager-p.patch

* Thu Apr 30 2026 Damien Thenot <damien.thenot@vates.tech> - 3.2.12-17.7
- Add 0143-fix-LVMSR-activate-chain-for-QCOW2-resize.patch
- Add 0144-Fix-qcow2util-fix-exception-handling-in-coalesceOnli.patch
- Add 0145-feat-use-preferred-image-formats-as-a-list.patch
- Add 0146-fix-cleanup-online-coalesce-would-crash.patch

* Fri Apr 24 2026 Damien Thenot <damien.thenot@vates.tech> - 3.2.12-17.6
- Limit the max size of QCOW2 VDI to be under 16TiB for compatibility with EXTSR

* Tue Apr 21 2026 Damien Thenot <damien.thenot@vates.tech> - 3.2.12-17.5
- Add 0101-fix-LVMSR-deactivate-unused-LVM-snap-base-before-del.patch

* Mon Apr 20 2026 Damien Thenot <damien.thenot@vates.tech> - 3.2.12-17.4
- Add patch for cbtlog on FileSR
- Add patch for udevSR not having a vdi_type

* Wed Apr 15 2026 Philippe Coval <philippe.coval@vates.tech> - 3.2.12-17.3
- fairlock: Fix upgrade warning by reloading service files

* Wed Apr 08 2026 Damien Thenot <damien.thenot@vates.tech> - 3.2.12-17.2
- Add QCOW2 support

* Mon Feb 02 2026 Ronan Abhamon <ronan.abhamon@vates.tech> - 3.2.12-17.1
- Rebase on 3.2.12-17
- Remove patches merged upstream:
  - 0092-metadata-improve-error-messages-when-vdi_type-is-mis.patch
- Add new patches:
  - 0093-fix-linstorvolumemanager-fix-typo-106.patch
  - 0094-fix-linstorvolumemanager-don-t-allow-InUse-volumes-t.patch
  - 0095-fix-cleanup-ensure-VDI-is-active-before-relink-119.patch
  - 0096-feat-linstor-simplify-get_controller_uri-using-ss-co.patch
  - 0097-fix-linstor-ignore-unknown-res-to-get-volume-info-12.patch
  - 0098-feat-linstor-parallelize-SR.scan-cleanup-vhd-util-ca.patch
  - 0099-fix-cleanup-properly-handle-FileSR-exception-for-sla.patch
  - 0100-Ensure-DRBD-sync-before-resizing-volumes-in-thick-co.patch
- *** Upstream changelog ***
  * Fri Dec 12 2025 Mark Syms <mark.syms@citrix.com> - 3.2.12-17
  - Backport changes from upstream.
  - remove flag gc_no_space from SR sm-config when not applicable
  - improve error messages when vdi_type is missing

* Mon Dec 15 2025 Ronan Abhamon <ronan.abhamon@vates.tech> - 3.2.12-16.1
- Rebase on 3.2.12-16
- Sync patches with our latest 3.2.12-8.3 branch
- Add new patches:
  - 0085-Stop-SMGC-service-on-SR-detach-to-prevent-orphaned-s.patch
  - 0086-fix-linstorvolumemanager-create-local-DB-path-when-r.patch
  - 0087-feat-linstorvolumemanager-raise-when-empty-device-pa.patch
  - 0088-fix-linstorvolumemanager-prevent-ops-on-version-mism.patch
  - 0089-fix-linstor-handle-deleted-volumes-during-UUID-updat.patch
  - 0090-fix-linstor-don-t-raise-if-volume-cannot-be-deleted-.patch
  - 0091-fix-linstor-print-DRBDs-open-during-chain-check-in-R.patch
  - 0092-metadata-improve-error-messages-when-vdi_type-is-mis.patch
  - 0093-Use-serial-instead-of-SCSI-ID-for-USB-devices-107.patch
- *** Upstream changelog ***
  * Fri Nov 21 2025 Mark Syms <mark.syms@citrix.com> - 3.2.12-16
  - CA-420515: log errors in GC when running in foreground
  - CA-419706: fix incorrect print syntax
  - CA-421013: ensure repeated CBT enable/disable works
  * Mon Nov 10 2025 Mark Syms <mark.syms@citrix.com> - 3.2.12-15
  - CA-418775: ensure getsize and sg_readcap agree on resize
  - CA-420307: encode synthetic SCSI data correctly
  * Wed Oct 15 2025 Mark Syms <mark.syms@citrix.com> - 3.2.12-14
  - CA-416486: leaf coalesce wait for GC
  * Tue Sep 30 2025 Mark Syms <mark.syms@citrix.com> - 3.2.12-13
  - CP-309718: calculate a moving average of leaf size in GC
  * Tue Sep 09 2025 Mark Syms <mark.syms@cloud.com> - 3.2.12-12
  - CA-414438 Defend against unexpected VDI name_description contents
  - CA-413899: Rescan lvs when activating
  * Mon Aug 18 2025 Mark Syms <mark.syms@cloud.com> - 3.2.12-11
  - Rebuild

* Tue Sep 23 2025 Damien Thenot <damien.thenot@vates.tech> - 3.2.12-10.2
- Add 0083-Remove-useless-loadLocked-param-on-vdi-methods-98.patch
- Add 0084-fix-largeblock-redo-VG-activation-using-custom-confi.patch

* Tue Sep 16 2025 Ronan Abhamon <ronan.abhamon@vates.tech> - 3.2.12-10.1
- Rebase on 3.2.12-10
- Sync patches with our latest 3.2.12-8.3 branch
- Add new patches:
  - 0064-chore-.github-workflows-use-ubuntu-24.04.patch
  - 0065-Fix-warns-reported-by-new-github-workflow.patch
  - 0066-Improve-LinstorSR.py-to-handle-thick-SR-creation-85.patch
  - 0067-Fix-LINSTOR-satellite-LS_KEEP_RES-regex.patch
  - 0068-fix-LinstorSR-Correctly-reference-a-variable-excepti.patch
  - 0069-Fix-GC-hidden-attribute-in-case-of-SIGTERM-signal-87.patch
  - 0070-fix-LinstorSR-robustify-DB-umount-call.patch
  - 0071-feat-Linstor-rewrite-linstorhostcall-logic.patch
  - 0072-feat-linstor-Add-new-debug-log-in-linstorhostcall-67.patch
  - 0073-fix-linstor-subsequent-fixes-for-linstorhostcall.patch
  - 0074-Fix-tests-of-CP-51843-add-unit-tests-for-setup_cache.patch
  - 0075-feat-LinstorSR-improve-DB-volume-robustness.patch
  - 0076-fix-linstorvolumemanager-robustify-usable-size-gette.patch
  - 0077-fix-linstorvhdutil-don-t-log-when-get_hosts_attached.patch
  - 0078-refactor-linstorvhdutil-simplify-linstorhostcall.patch
  - 0079-fix-linstorvhdutil-call-local-method-when-possible-i.patch
  - 0080-fix-linstorvhdutil.py-remove-useless-param-on-call_r.patch
  - 0081-chore-pylintrc-get-rid-of-E1120-errors-for-LINSTOR-u.patch
  - 0082-fix-linstorvhdutil-support-missing-session-97.patch
- *** Upstream changelog ***
  * Fri Jul 04 2025 Mark Syms <mark.syms@cloud.com> - 3.2.12-10
  - CA-413209: remove dangling reference to rawhba
  - CP-308587: update NetApp multipath as requested
  * Wed Jun 18 2025 Mark Syms <mark.syms@cloud.com> - 3.2.12-9
  - CA-395221: require systemd target
  * Tue May 27 2025 Mark Syms <mark.syms@cloud.com> - 3.2.12-8
  - CP-53692 SR attach with kicking the mpathcount pipe
  - CA-411163: refuse to attach if we see multiple SCSI IDs for SR PVs
  * Tue Apr 08 2025 Mark Syms <mark.syms@cloud.com> - 3.2.12-7
  - CA-409231: Report IntelliCache stats when parent is NBD.
  * Mon Mar 31 2025 Mark Syms <mark.syms@cloud.com> - 3.2.12-6
  - CA-407743: do not try to add memory caching and intellicache
  * Tue Mar 25 2025 Mark Syms <mark.syms@cloud.com> - 3.2.12-5
  - CA-408105: add logging to failure paths
  - CA-408452: remove VDI parent if it does not have one
  - CP-51843:  extend IntelliCache coverage
  * Tue Mar 04 2025 Mark Syms <mark.syms@cloud.com> - 3.2.12-4
  - CA-407343: do not remove the parent's vhd-parent in leaf GC
  - Revert the changes in 2979937bbb7 (CA-397084)
  - CP-50026 Ensure mpathcount runs after multipath deactivate

* Fri Jul 04 2025 Yann Dirson <yann.dirson@vates.fr> - 3.2.12-3.3
- Add missing dependency on libcgroup-tools, uses cgclassify(1)
- Drop dependency on old and unused python3-future
- Refresh patch not applying on Alma10 due to fuzz

* Tue Jun 03 2025 Ronan Abhamon <ronan.abhamon@vates.tech> - 3.2.12-3.2
- Prevent leaf coalesce during migration for LINSTOR (CA-400106)
- Use GC daemon code for LINSTOR like other drivers

* Thu Mar 20 2025 Ronan Abhamon <ronan.abhamon@vates.tech> - 3.2.12-3.1
- Rebase on 3.2.12-3
- Sync patches with our latest 3.2.12-8.3 branch
- Remove patches merged upstream:
  - 0028-CA-398425-correctly-check-for-multiple-targets-in-iS.patch
  - 0030-fix-getAllocatedSize-is-incorrect-75.patch
  - 0047-Define-and-details-attr-on-Failure-mock.patch
  - 0064-feat-add-HPE-Nimble-multipath-configuration.patch
- *** Upstream changelog ***
  * Tue Feb 11 2025 Mark Syms <mark.syms@cloud.com> - 3.2.12-3
  - CA-405381: update mpathcount while xapi is not enabled
  * Thu Feb 06 2025 Mark Syms <mark.syms@cloud.com> - 3.2.12-2
  - CA-403593: don't log session refs
  * Mon Jan 06 2025 Mark Syms <mark.syms@cloud.com> - 3.2.12-1
  - CA-400789: Do not exclude parentless VDIs from cacheing
  - CP-52844: allow for open session to be passed to sr_get_capability
  - CP-52852: add handler for xmlrpc ProtocolError
  - fix(cleanup.py): bad live coalesce check regarding FileSR
  * Tue Nov 19 2024 Mark Syms <mark.syms@cloud.com> - 3.2.11-1
  - CP-42675: send messages to Xapi if GC has insufficient space
  - CP-52620: enable read-through cache on persistent leaf
  * Tue Nov 05 2024 Mark Syms <mark.syms@cloud.com> - 3.2.10-1
  - CA-397084: SR scan tries to deactivate LV in use by tapdisk
  - CA-399644: if we make progress do not abort the GC or evaluate criteria
  - CA-400743: perform post snapshot rename in ioretry
  - CA-401068: if iSCSI device path is not found scan the bus
  * Wed Oct 09 2024 Mark Syms <mark.syms@cloud.com> - 3.2.9-3
  - CP-51658: install stop gc helper script
  - CA-399643 Use full paths when stopping fairlock on upgrade
  - CA-396655: check xapi is enabled before starting multipath reporting
  - CA-396658: check xapi is enabled before checking SR health
  - CA-400106: disable leaf coalesce with VDI snapshot secondary
  * Tue Sep 24 2024 Tim Smith <tim.smith@cloud.com> - 3.2.8-2
  - CA-399643 Use full paths when stopping fairlock on upgrade
  * Fri Sep 06 2024 Robin Newton <robin.newton@cloud.com> - 3.2.8-1
  - CA-398958 Cope with concurrent read-only activations
  * Wed Sep 04 2024 Mark Syms <mark.syms@cloud.com> - 3.2.7-1
  - CA-398425: correctly check for multiple targets in iSCSI
  * Wed Aug 21 2024 Mark Syms <mark.syms@cloud.com> - 3.2.6-1
  - CA-395560: Log exception details when LUN refresh fails
  - CA-396124: amend criteria under which the garbage collector aborts
  - CA-397084: Log any user of LV at deactivate
  - CP-51214: stop cgrules triggering errors on update
  * Tue Jul 23 2024 Tim Smith <tim.smith@cloud.com> - 3.2.5-1
  - CA-395554 Stop fairlock services on package upgrade
  * Mon Jul 22 2024 Mark Syms <mark.syms@cloud.com> - 3.2.4-1
  - Add missing sg3_utils dependency
  - Update multipath config for Dell, IBM and Nimble arrays

* Tue Feb 18 2025 Ronan Abhamon <ronan.abhamon@vates.tech> - 3.2.3-1.17
- Add 0065-fix-cleanup.py-resize-on-a-primary-host-82.patch

* Mon Jan 20 2025 Yann LE BRIS <yann.lebris@vates.tech> - 3.2.3-1.16
- Add 0061-Fix-LVHDSR.load-set-other_conf-in-cond-branch-to-pre.patch
- Add 0062-fix-cleanup.py-protect-LinstorSR-init-against-race-c.patch
- Add 0063-Fix-filter-to-reject-other-device-types-77.patch
- Add 0064-feat-add-HPE-Nimble-multipath-configuration.patch

* Thu Dec 19 2024 Ronan Abhamon <ronan.abhamon@vates.tech> - 3.2.3-1.15
- Fix missing mypy "@override" import in nfs-on-slave script

* Wed Dec 11 2024 Ronan Abhamon <ronan.abhamon@vates.tech> - 3.2.3-1.14
- Sync fork-load-daemon script with http-nbd-transfer (v1.5.0)
- Fix coalesce process for LINSTOR SRs
- Many code improvements for issues detected by mypy

* Wed Nov 27 2024 Damien Thenot <damien.thenot@vates.tech> - 3.2.3-1.13
- Replace 0030-fix-cleanup.py-bad-live-coalesce-check-regarding-Fil.patch with 0030-fix-getAllocatedSize-is-incorrect-75.patch
- Ensure correct allocatedSize for FileVDI in cleanup.py

* Tue Nov 26 2024 Damien Thenot <damien.thenot@vates.tech> - 3.2.3-1.12
- Add 0030-fix-cleanup.py-bad-live-coalesce-check-regarding-Fil.patch

* Mon Sep 09 2024 Ronan Abhamon <ronan.abhamon@vates.tech> - 3.2.3-1.7
- Import 8.2 LINSTOR changes on 8.3:
- Robustify HA: use a specific group with a replication count of 3
- Export helpers in linstor-manager regarding network interfaces
- Improve health-check helper: more details and simple API
- Fix pause/unpause: always load a valid VHD chain
- Robustify remote "vhdutil check" command
- Robustify SR destruction
- Prevent diskless destruction on master host
- Prevent tiebreaker destruction
- Reduce LINSTOR vhdutil queries

* Tue Sep 03 2024 Samuel Verschelde <stormi-xcp@ylix.fr> - 3.2.3-1.4
- Add 0028-CA-398425-correctly-check-for-multiple-targets-in-iS.patch
- Restore the sr_health_check service and the code which goes with it.

* Mon Aug 19 2024 Samuel Verschelde <stormi-xcp@ylix.fr> - 3.2.3-1.3
- %%preun: Move command above exit 0 so that it's executed
- Properly disable the removed sr_health_check.timer
- Also remove the dangling symlink if still present due to improper removal
  of the timer in sm-3.2.0-1.5

* Mon Aug 19 2024 Samuel Verschelde <stormi-xcp@ylix.fr> - 3.2.3-1.2
- Don't try to patch /etc/cgrules.conf when the patch was already applied
- Fixes update warning

* Tue Aug 13 2024 Benjamin Reis <benjamin.reis@vates.tech> - 3.2.3-1.1
- Rebase on 3.2.3-1
- Add 0028-reflect-upstream-changes-in-our-tests.patch
- *** Upstream changelog ***
- * Thu Jul 04 2024 Mark Syms <mark.syms@cloud.com> - 3.2.3-1
- - CA-393194: Fix pvremove failure
- * Mon Jun 24 2024 Mark Syms <mark.syms@cloud.com> - 3.2.2-1
- - CP-49689: remove reverse dependency on SR from xs_errors
- - CP-49775 convert SMGC to systemd service
- - CP-49720 Move LOCK_TYPE_RUNNING from cleanup.py to lock.py

* Mon Aug 12 2024 Benjamin Reis <benjamin.reis@vates.tech> - 3.2.1-1.1
- Rebase on 3.2.1-1
- *** Upstream changelog ***
- * Wed May 29 2024 Mark Syms <mark.syms@cloud.com> - 3.2.1-1
- - Use python3 rather than python3.6
- - CA-390937: fix conflict between GC and SR detach
- - CA-392989: improve diagnostics for tests

* Thu Aug 01 2024 Benjamin Reis <benjamin.reis@vates.fr> - 3.2.0-1.5
- Add 0027-Revert-CA-379329-check-for-missing-iSCSI-sessions-an.patch

* Tue Jul 30 2024 Ronan Abhamon <ronan.abhamon@vates.fr> - 3.2.0-1.4
- Add 0026-feat-LVHDSR-add-a-way-to-modify-config-of-LVMs-60.patch

* Tue Jul 30 2024 Ronan Abhamon <ronan.abhamon@vates.fr> - 3.2.0-1.3
- Reload automatically multipathd config after each update

* Fri Jun 28 2024 Ronan Abhamon <ronan.abhamon@vates.tech> - 3.2.0-1.2
- Fix 3.2.0 rebase which prevents VMs from starting

* Mon Jun 24 2024 Benjamin Reis <benjamin.reis@vates.tech> - 3.2.0-1.1
- Rebase on 3.2.0-1
- Drop 0001-XCP-ng-cherry-pick-of-CP-45750-get-storage-init-test.patch
- Drop 0026-Implement-correctly-fake_import-in-test_on_slave.py.patch
- Drop 0027-fix-NFSSR-ensure-we-can-attach-SR-during-attach_from.patch
- *** Upstream changelog ***
- * Fri May 17 2024 Mark Syms <mark.syms@cloud.com> - 3.2.0-1
- - CA-387861 Introduce fair locking subsystem
- - CA-384942: use resolved CD path for error checking
- - CA-392823: ensure no device mapper conflicts in LVHDSR detach
- * Wed Mar 27 2024 Mark Syms <mark.syms@citrix.com> - 3.1.0-1
- - CP-45750: Allow for alternative local storage SR types
- - Release 3.0.13
- * Tue Mar 26 2024 Mark Syms <mark.syms@citrix.com> - 3.0.13-2
- - CA-388353: Fix context in cgrules patch triggerin script
- - CA-379287 Cope with fs-encoded XMLRPC request on command line
- - CP-383791 Fix handling of UTF-8 in srmetadata.py
- - CP-45514: set ownership and permissions on backend
- - CA-371791: Fix world readable permissions on EXTSR
- - CA-384030 Ignore awkardly named images in ISO SRs
- - CP-45927: set multipath checker for Equalogic 100E-00 to tur
- - CA-377454: ensure that the iscsiadm running lock exists
- - CA-384783 Probe for NFS4 when rpcinfo does not include it
- - CA-253490 Add missing error codes
- - CP-46807: reduce logs from scheduler set errors
- - fix(NFSSR): ensure we can attach SR during attach_from_config call
- - CP-39600: Rework LVM locking to use fair lock queue
- - fix(ISOSR): type accepts 'nfs_iso' not 'nfs' as the docs claim
- - CA-386281 CIFS username can be omitted in ISO SR
- - CP-46863 Dump Multipath Status from Storage Manager
- - CA-386479: ensure we login to all iSCSI Target Portal Groups
- - CP-39600: remove stray print call
- - CA-385069: Remove unnecessary LvmContext wrap
- - CA-387770 Improve error message for readonly shares
- - CA-388451: ensure that xapi sessions are logged out
- - Always remove the RO/RW tag from VDIs in case of failure
- - CA-387770 increase NFSSR and SMBSR test coverage
- - CA-386316 Fix race condition between sr_detach and GC
- - CP-47841: update multipath configuration for PURE Storage
- - CA-387770: check for read-only shared fs at create
- - CP-48018: Update to systemd to manage services
- - CA-388933: rework GC Active lock to ensure GC starts

* Tue Apr 23 2024 Damien Thenot <damien.thenot@vates.tech> 3.0.12-12.3
- Updated 0028-feat-LargeBlock-introduce-largeblocksr-51.patch
- Add a clearer error message for multidevices config not being accepted

* Fri Apr 12 2024 Damien Thenot <damien.thenot@vates.tech> 3.0.12-12.2
- Add 0028-feat-LargeBlock-introduce-largeblocksr-51.patch

* Wed Apr 10 2024 Ronan Abhamon <ronan.abhamon@vates.fr> - 3.0.12-12.1
- Rebase on 3.0.12-12
- Add 0001-XCP-ng-cherry-pick-of-CP-45750-get-storage-init-test.patch
- Apply correctly: 0027-fix-NFSSR-ensure-we-can-attach-SR-during-attach_from.patch
- *** Upstream changelog ***
- * Fri Feb 16 2024 Mark Syms <mark.syms@citrix.com> - 3.0.12-12
- - CA-386316 Fix race condition between sr_detach and GC
- - CA-388808: only patch cgrules if our setting is missing
- - CA-388811 Don't tell xapi whether SR supports hard links when there's no session
- - CP-47841: update multipath configuration for PURE Storage
- * Tue Feb 13 2024 Mark Syms <mark.syms@citrix.com> - 3.0.12-11
- - CP-45750 Allow for alternative local storage SR types
- * Thu Feb 08 2024 Mark Syms <mark.syms@citrix.com> - 3.0.12-10
- - CA-387770 increase NFSSR and SMBSR test coverage
- - CA-383076 Before returning open files from /proc ensure PIDs are alive
- * Tue Feb 06 2024 Mark Syms <mark.syms@citrix.com> - 3.0.12-9
- - CA-387770 Improve error message for readonly shares
- - CA-388451: Ensure that xapi sessions are logged out
- * Mon Jan 29 2024 Mark Syms <mark.syms@citrix.com> - 3.0.12-8
- - CA-388353: fix patch context for cgrules.conf triggerin script
- - CP-46807: reduce logs from scheduler set errors
- * Mon Jan 15 2024 Mark Syms <mark.syms@citrix.com> - 3.0.12-7
- - CA-386281 CIFS username can be omitted in ISO SR
- - CA-386479: ensure we login to all iSCSI Target Portal Groups
- - CP-46863 Dump Multipath Status from Storage Manager

* Thu Feb 22 2024 Ronan Abhamon <ronan.abhamon@vates.fr> - 3.0.12-6.2
- Ensure we can always attach NFS SR during attach_from_config call
- Always activate LVs for LINSTOR if attach from config is asked
- Create VHD diskless chain for LINSTOR during snapshots
- Robustify LINSTOR resize when a volume has just been created

* Wed Jan 24 2024 Ronan Abhamon <ronan.abhamon@vates.fr> - 3.0.12-6.1
- Rebase on 3.0.12-6
- Drop 0022-Fix-vdi-ref-when-static-vdis-are-used.patch
- Drop 0024-Support-IPv6-for-NFS-ISO-SR.patch
- Import sm 8.2 LINSTOR fixes on 8.3:
- Make sure VDI.delete doesn't throw under specific conditions
- Add drbd in the blacklist of multipath.conf
- Autoselect destination host for clone
- Clone/snapshot without increasing volume size
- *** Upstream changelog ***
- * Wed Nov 22 2023 Tim Smith <tim.smith@citrix.com> - 3.0.12-6
- - Backport fix for CA-384030 from upstream
- - CA-377454: ensure iscsiadm lock file is present
- - CP-45927: Change the pathselector used on Equalogic 100E-00
- - CA-384783 Probe for NFS4 when rpcinfo does not include it
- * Mon Oct 30 2023 Mark Syms <mark.syms@citrix.com> - 3.0.12-5
- - rebuild
- * Wed Oct 18 2023 Mark Syms <mark.syms@citrix.com> - 3.0.12-4
- - CA-379287 Cope with fs-encoded XMLRPC request on command line
- - CA-383791 fix LVM SR issues with wide character names
- - CA-371791: ensure that file SR mounts are not world readable
- * Fri Sep 29 2023 Mark Syms <mark.syms@citrix.com> - 3.0.12-3
- - rebuild
- * Fri Sep 29 2023 Mark Syms <mark.syms@citrix.com> - 3.0.12-2
- - CP-45514: set ownership and perms on backend device
- * Tue Sep 26 2023 Mark Syms <mark.syms@citrix.com> - 3.0.12-1
- - Support IPv6 for NFS ISO SR
- - CA-339581: Report NFS version incompatibilities for ISO SRs
- - CA-381221: Increase NFS timeouts to the expected value
- * Wed Sep 06 2023 Mark Syms <mark.syms@citrix.com> - 3.0.11-1
- - CA-282738: fix bad exception thrown in mountOverSMB
- - CA-372064: storage-init don't try to make Local storage if it already exists.
- - CA-355289: if the SR is not plugged on GC startup wait a little while
- - CP-40871: use returned sector count to calculate GC speed
- - CP-40871: use VHD allocation size in checking canLiveCoalesce
- - CA-379315 Use XE_SR_ERRORCODES in the LVM journaller
- - Update multipath.conf with support for HP/HPE MSA storage appliances
- - Fix use of vdi-ref when static vdis are used

* Fri Jan 12 2024 Ronan Abhamon <ronan.abhamon@vates.fr> - 3.0.10-1.4
- Add 0023-Repair-coverage-to-be-compatible-with-8.3-test-env.patch
- Add 0024-Support-IPv6-for-NFS-ISO-SR.patch
- Add 0025-Support-IPv6-in-Ceph-Driver.patch
- Import sm 8.2 LINSTOR fixes on 8.3:
- Assume VDI is always a VHD when the info is missing during cleanup
- Remove SR lock during thin attach/detach
- Ensure database is mounted during scan
- Restart drbd-reactor in case of failure
- Retry in case of failure during mkfs call on database
- Avoid diskless creation when a new resource is added
- Remove diskless after VDI.detach calls
- Ignore volumes marked with a DELETED flag in GC
- Ensure detach never fails on plugin failure
- Don't try to repair persistent volumes in GC
- Wait for a "ready" state during attach to open the DRBD path
- GC support resized volumes
- Ensure we can deflate on any host after a journal rollback
- Robustify SR destroy

* Tue Sep 19 2023 Ronan Abhamon <ronan.abhamon@vates.fr> - 3.0.10-1.2
- Import sm 8.2 LINSTOR fixes on 8.3:
- Ensure we always have a device path during leaf-coalesce calls
- Always use lock.acquire() during attach/detach
- Make sure hostnames are unique at SR creation
- Ensure we can attach non-special static VDIs
- Ensure we can detach when deflate call is not possible

* Tue Sep 19 2023 Samuel Verschelde <stormi-xcp@ylix.fr> - 3.0.10-1.1
- Rebase on 3.0.10-1
- Drop 0002-Add-TrueNAS-multipath-config.patch
- Drop 0020-Fix-blktap-error-mapping-in-python3.patch
- *** Upstream changelog ***
- * Tue Aug 01 2023 Mark Syms <mark.syms@citrix.com> - 3.0.10-1
- - CA-379329: install and enable sr_health_check_timer
- * Wed Jul 05 2023 Mark Syms <mark.syms@citrix.com> - 3.0.9-1
- - FileSR: fix error code
- - FileSR: get rid of unused loadLocked parameter in calls
- - drivers: removed use code in .vdi() and associated loadLocked arg
- - EXTSR: get rid of superfluous explicit line continuations
- - CA-379434: extend wait for multipath to 30 seconds
- - Support recent version of coverage tool (coverage 7.2.5)
- * Wed Jun 21 2023 Mark Syms <mark.syms@citrix.com> - 3.0.8-1
- - CA-374612: extend wait for multipath device arrival to 30 seconds
- - CA-378768: set scheduler on multipath device
- [... rebuilds]
- * Wed May 31 2023 Mark Syms <mark.syms@citrix.com> - 3.0.7-1
- - Set schedulers correctly on 6.x kernel
- [... rebuilds]
- * Wed Mar 29 2023 Mark Syms <mark.syms@citrix.com> - 3.0.6-1
- - remove uninstall operations now unrelated to this package
- - CA-375367 NFS timeout parameters not always set correctly
- - CP-27709: filter error messages about ioctl not supported in trim
- - CA-375968: multi session iSCSI updates
- - Upstream changes to harmonise multipath configuration
- * Tue Feb 21 2023 Mark Syms <mark.syms@citrix.com> - 3.0.4-2
- - More python3 string fixes
- * Mon Feb 20 2023 Mark Syms <mark.syms@citrix.com> - 3.0.4-1
- - Python3 string fixes

* Tue Aug 22 2023 Guillaume Thouvenin <guillaume.thouvenin@vates.tech> - 3.0.3-1.5
- Fix issues when running quicktest on ZFS and LVMoISCSI
- Add 0023-Remove-SR_PROBE-from-ZFS-capabilities-36.patch
- Add 0024-Fix-vdi-ref-when-static-vdis-are-used.patch

* Mon Jul 31 2023 Benjamin Reis <benjamin.reis@vates.fr> - 3.0.3-1.4
- Drop 0006-Re-add-the-ext4-driver-for-users-who-need-to-transit.patch

* Thu Jul 20 2023 Ronan Abhamon <ronan.abhamon@vates.fr> - 3.0.3-1.3
- LINSTOR driver support for XCP-ng 8.3
- Add 0021-Fix-blktap-error-mapping-in-python3.patch
- Add 0022-feat-LinstorSR-import-all-8.2-changes.patch
- Add 0023-feat-LinstorSR-is-now-compatible-with-python-3.patch

* Thu May 04 2023 Yann Dirson <yann.dirson@vates.fr> - 3.0.3-1.1
- Rebase on sm 3.0.3
- Patches for python3 compat.
- Switch interpreter to python3 in drivers.
- Use python36-bitarray not python3-bitarray.
- Use python36-pylint not python3-pylint.
- BuildRequires: python36-mock for %check.
- *** Upstream changelog ***
- * Fri Jan 27 2023 Mark Syms <mark.syms@citrix.com> - 3.0.3-1
- - Include exportname in NBD data for attach
- * Tue Jan 17 2023 Mark Syms <mark.syms@citrix.com> - 3.0.2-1
- - CBT python3 fixes
- * Thu Jan 12 2023 Mark Syms <mark.syms@citrix.com> - 3.0.1-1
- - Check for open tapdisk NBD sockets before shutting down
- * Tue Oct 25 2022  <mark.syms@citrix.com> - 3.0.0-1
- - Migrate to Python3

* Thu Dec 15 2022 Ronan Abhamon <ronan.abhamon@vates.fr> - 2.46.16-1.1
- Rebase on sm 2.46.16
- *** Upstream changelog ***
- * Wed Sep 21 2022 Tim Smith <tim.smith@citrix.com> - 2.46.16-1
- - CA-370572: relinking is a transient property, do not copy to clones
- - CA-370696 Do not attempt to validate device or NFS server paths
- * Wed Aug 31 2022 Mark Syms <mark.syms@citrix.com> - 2.46.15-1
- - CA-353437: give coalesce tracker grace iterations to make progress
- - CA-353437: activate a FIST point in the coalesce tracker for test injection
- - Add multipath configuration for Dell ME4
- * Wed Aug 31 2022  <mark.syms@citrix.com> - 2.46.14-2
- - CA-368585: Remove dependency on lvm2-sm-config
- * Mon Aug 22 2022 Mark Syms <mark.syms@citrix.com> - 2.46.14-1
- - CA-370037: report errors from NFS correctly
- * Tue Aug 16 2022 Mark Syms <mark.syms@citrix.com> - 2.46.13-1
- - Multipath fixes
- * Mon Jul 25 2022 Mark Syms <mark.syms@citrix.com> - 2.46.12-1
- - CA-368769: extend the timeout on tap-ctl close

* Mon Sep 19 2022 Ronan Abhamon <ronan.abhamon@vates.fr> - 2.46.11-1.2
- Re-enable tests, test file coverage rate is now 100%

* Thu Sep 01 2022 Ronan Abhamon <ronan.abhamon@vates.fr> - 2.46.11-1.1
- Rebase on CH 8.3 Preview
- Remove patches merged upstream
- Keep other patches still necessary.

* Wed Jun 22 2022 Mark Syms <mark.syms@citrix.com> - 2.46.11-1
- Remove use of eval
- Raise explicit error in case of NFS mount failure

* Wed May  4 2022 Mark Syms <mark.syms@citrix.com> - 2.46.10-2
- Add requires for lvm2-sm-config

* Fri Mar 18 2022 Mark Syms <mark.syms@citrix.com> - 2.46.10-1
- CA-365359: cope with on_slave.is_open passing server=None
- Fix timeout_call: alarm must be reset in case of success
- timeout_call returns the result of user function now

* Mon Dec 13 2021 Mark Syms <mark.syms@citrix.com> - 2.46.9-1
- CP-38670: add dependency on python-monotonic
- Update product identification for QNAP iSCSI storage

* Thu Oct 07 2021 Mark Syms <mark.syms@citrix.com> - 2.46.8-1
- CA-359453: fallback to rename in snapshot if hardlinks are not supported
- CP-38316: Update pathchecker for EQL to be readsector0

* Mon Oct 04 2021 Mark Syms <mark.syms@citrix.com> - 2.46.7-1
- CP-38283: Support explicit NFS 4.0 version choice
- CP-38283: allow any NFS 4.x version
- CA-359621: fix regression in error handler

* Tue Sep 28 2021 Mark Syms <mark.syms@citrix.com> - 2.46.6-1
- CA-359304: ignore relinking and activating tags in update_sm_config

* Wed Sep  8 2021 Mark Syms <mark.syms@citrix.com> - 2.46.5-2
- Dummy build

* Tue Sep 07 2021 Mark Syms <mark.syms@citrix.com> - 2.46.5-1
- CA-327302: report signals in CommandException
- CA-352880: when deleting an HBA SR remove the kernel devices

* Mon Aug 09 2021 Mark Syms <mark.syms@citrix.com> - 2.46.4-1
- CA-356761: ensure that children are always reloaded on relink
- CA-334762: Fix VDI import with storage driver domains
- CA-356983: ignore more rules on td/nbd devices

* Thu Jul 15 2021 Mark Syms <mark.syms@citrix.com> - 2.46.3-1
- CA-356645: use "self.session is None" not "self.session == None"
- CP-37498: Fix all E711 errors in SM

* Tue Jul 13 2021 Mark Syms <mark.syms@citrix.com> - 2.46.2-1
- CA-356234: don't run repair if parent is raw
- CA-356102: retry LV commands when 'Incorrect checksum in metadata' reported
- CA-356411: correct check for session

* Wed Jun 16 2021 Mark Syms <mark.syms@citrix.com> - 2.46.1-1
- CA-355401: make post attach scan best effort and report errors
- CA-355289: ensure xapi is initialised before starting GC
- If not NFS ACLs provided, assume everyone (external contributor)

* Mon May 24 2021 Mark Syms <mark.syms@citrix.com> - 2.46.0-1
- CA-354692: check for device parameter in create/probe calls

* Tue May 18 2021 Mark Syms <mark.syms@citrix.com> - 2.45.0-1
- Remove OCFS SRs
- CA-354228: Reinstate load calls in _pathrefresh

* Wed Apr 14 2021 Mark Syms <mark.syms@citrix.com> - 2.44.0-2
- CP-36641: Fix build dependencies

* Tue Mar 02 2021 Mark Syms <mark.syms@citrix.com> - 2.44.0-1
- CA-352165: check for device key in dconf before referencing

* Tue Feb 23 2021 Mark Syms <mark.syms@citrix.com> - 2.43.0-1
- CA-351674: Reduce the frequency and cost of pathrefresh calls

* Tue Feb 16 2021 Mark Syms <mark.syms@citrix.com> - 2.42.0-1
- Support IPv6 in NFS

* Wed Feb 03 2021 Mark Syms <mark.syms@citrix.com> - 2.41.0-1
- Remove deprecated rawhba package

* Mon Jan 25 2021 Mark Syms <mark.syms@citrix.com> - 2.40.0-1
- CA-350871: optimise locking in LVHDSR snapshot

* Wed Jan 06 2021 Mark Syms <mark.syms@citrix.com> - 2.39.0-1
- New release
- PEP8 housekeeping cleanup
- CA-350437: simplify 02vhd-cleanup to only handle LVM refcounts

* Thu Dec 10 2020 Mark Syms <mark.syms@citrix.com> - 2.38.0-1
- New release

* Fri Dec 04 2020 Mark Syms <mark.syms@citrix.com> - 2.37.0-1
- Improved logging

* Mon Nov 30 2020 Mark Syms <mark.syms@citrix.com> - 2.36.0-2
- Enable sonarqube

* Wed Nov 25 2020 Mark Syms <mark.syms@citrix.com> - 2.36.0-1
- CA-349188: only check for the initator name, alias is optional

* Fri Nov 06 2020 Mark Syms <mark.syms@citrix.com> - 2.35.0-1
- EMC-75: add config for new DellEMC PowerStore array
- Add TrueNAS ALUA support

* Tue Oct 13 2020 Mark Syms <mark.syms@citrix.com> - 2.34.0-1
- Stage 1 futurize on SM
- CA-346583: make set-iscsi-initiator idempotent
- CA-346590: log when activating flag removed

* Wed Sep 30 2020 Mark Syms <mark.syms@citrix.com> - 2.33.0-1
- CA-333441 create directory for set-iscsi-initiator
- CA-344254: address race between GC and VDI activate

* Tue Sep 15 2020 Mark Syms <mark.syms@citrix.com> - 2.32.0-1
- Use object member session instead of creating a new one
- CA-344254: add unit tests for blktap2.activate
- CA-344254: add tests for coalesce

* Tue Sep 01 2020 Mark Syms <mark.syms@citrix.com> - 2.31.0-1
- CP-32998 - Use cgclassify to move tapdisk into pre configured vm.slice and vm-blktap.slice
- CA-343115: ensure device symlinks are created correctly even when path count not required

* Mon Jul 13 2020 Mark Syms <mark.syms@citrix.com> - 2.30.0-1
- CA-340203: remove name header from mpath map list
- CP-34042: Add unit tests for mpath utils and remove dead code
- CP-33617 Initial set of unit tests for mpathcount.py
- Add unit tests for blktap2.TapCtl
- CP-33629 - Unit tests for HBA
- CA-341777: pass args in the correct order

* Fri May 29 2020 Mark Syms <mark.syms@citrix.com> - 2.29.0-1
- CA-339329 firstboot scripts shouldn't sync DB when upgrading

* Wed May 20 2020 Mark Syms <mark.syms@citrix.com> - 2.28.0-1
- CA-338619: log the hostname when asking slaves
- CA-332978: Ensure that multipath reconnects after failure
- CA-332978: Only force reload multipath on start

* Tue Apr 21 2020 Mark Syms <mark.syms@citrix.com> - 2.27.0-1
- CA-337772: remove dead code handling qcow files.
- CP-33292: add read caching capability flags

* Tue Apr 07 2020 Mark Syms <mark.syms@citrix.com> - 2.26.0-1
- CA-337352: just idempotently unlink NBD symlinks on deactivate

* Wed Mar 25 2020 Mark Syms <mark.syms@citrix.com> - 2.25.0-1
- CA-331454: Handle interrupted SMGC during hotfix application

* Fri Mar 13 2020 Mark Syms <mark.syms@citrix.com> - 2.24.0-1
- CA-335092: after an update we use the new SM but the NBD link won't be there

* Wed Mar 11 2020 marksy <mark.syms@citrix.com> - 2.23.0-1
- CA-335771: call tap-ctl close with a timeout

* Mon Mar 09 2020 Mark Syms <mark.syms@citrix.com> - 2.22.0-1
- Filter out USB storage from HBA device, since USB storage is already managed by udev SM
- CA-335351: ensure async tasks are cleaned up
- CP-31856 - Return nbd socket as parameter to XAPI
- CA-335178: If we don't need tap we dont have NBD
- CA-335178: Fix unitialized variable
- CA-335721: Add missing case blktap2 for cached devices.

* Wed Jan  8 2020 Mark Syms <mark.syms@citrix.com> - 2.21.0-1
- CA-333441: add script to update iSCSI IQN and restart daemons

* Mon Jan 06 2020 Mark Syms <mark.syms@citrix.com> - 2.20.0-1
- CP-31089: Move storage firstboot scripts out of xenserver-firstboot
- CA-332890: trigger mpath count when multipath dm device added/removed
- CA-331453: Ensure all v1 GC processes are killed upon master promotion.
- CA-332806: Lock speedfile and use atomic write to prevent corruption during abort.
- Fix xe-mount-iso-sr command name in error message

* Thu Dec 12 2019 Mark Syms <mark.syms@citrix.com> - 2.19.0-1
- CA-332806 - Fix type mismatch when processing speed file
- CA-332801: use slightly longer timeout for testing connectivity

* Tue Dec 10 2019 Mark Syms <mark.syms@citrix.com> - 2.18.0-1
- CP-32433: refine the conditions under which mpath count will trigger
- CP-32433: kick the multipath and usb scanners at start
- CA-324971: lock LVM commands to avoid concurrency clashes
- CP-32204: Dynamic limits to leaf coalesce using storage speed estimate.

* Wed Nov  6 2019 Mark Syms <mark.syms@citrix.com> - 2.17.0-1
- CA-329845 - Remove usage of credentials file for CIF
- CA-329841 - Sanitise chaps incoming usage

* Tue Oct 29 2019 Mark Syms <mark.syms@citrix.com> - 2.16.0-1
- LUNperVDI supports multipathed LUN

* Fri Oct 11 2019 Mark Syms <mark.syms@citrix.com> - 2.15.0-1
- CA-328536: If we give up on leaf-coalesce make sure we do so until process exits

* Wed Sep 25 2019 Mark Syms <mark.syms@citrix.com> - 2.14.0-1
- CP-32203: report VHD sizes when abandoning leaf coalesce
- CA-327382: reap child processes

* Mon Sep 02 2019 Mark Syms <mark.syms@citrix.com> - 2.13.0-1
- CP-32027: remove snapwatchd

* Wed Aug 07 2019 Mark Syms <mark.syms@citrix.com> - 2.12.0-1
- CA-324815: lock the SR in GC before deleting orphans.

* Tue Aug 06 2019 Mark Syms <mark.syms@citrix.com> - 2.11.0-1
- CA-323702: fcntl locks are per process, so need to reference count.

* Mon Jul 22 2019 Mark Syms <mark.syms@citrix.com> - 2.10.0-1
- CA-315318: optimise mpathcount, we only need to call once per SCSI ID
- CA-315318: refine udev trigger conditions for mpath count

* Tue Jul 09 2019 Mark Syms <mark.syms@citrix.com> - 2.9.0-1
- CA-323050: check that at least one iSCSI session established
- CA-323394: Stop tapdisk process inheriting fds from sm process
- CP-23299: add test for HFX-651

* Mon Jun 03 2019 Mark Syms <mark.syms@citrix.com> - 2.8.0-1
- Avoid exceptions from LV existance checks
- CA-314822: use scanLocked in should_prempt to avoid SR contents changing during scan

* Wed May 08 2019 Mark Syms <mark.syms@citrix.com> - 2.7.0-1
- CA-316157: Check if any garbage collection needs to be done before going quiet
- CA-309979 Fix Storage Manager initialisation
- CA-315152: gc_force needs to take gc_active lock not running

* Tue Apr 16 2019 Mark Syms <mark.syms@citrix.com> - 2.6.0-1
- CA-314717 Explicit stdout and stderr for scan services

* Tue Apr 09 2019 Mark Syms <mark.syms@citrix.com> - 2.5.0-1
- CA-312605: Allow config of pause in _gcLoop.

* Mon Apr 01 2019 Mark Syms <mark.syms@citrix.com> - 2.4.0-1
- CA-313960: ensure that mpathcount trigger correctly

* Fri Mar 22 2019 Mark Syms <mark.syms@citrix.com> - 2.3.0-1
- CA-311551: do not trigger mpath count for nbd devices
- CA-298641: be more benign on removing host tag
- CA-273708: improve VHD scan for file-based SR
- CA-312608: Set scheduler to noop for tdX devices

* Fri Feb 15 2019 Mark Syms <mark.syms@citrix.com> - 2.2.0-1
- Update MAINTAINERS file
- CA-247723: wait for udevadm settle in LVM create

* Wed Feb 06 2019 Mark Syms <mark.syms@citrix.com> - 2.0.0-1
- Update NFS unit tests to make intent clearer
- Properly strip output of scsi_id
- NFS 4.1 Support
- CA-262506: Remove sec=ntlm from SMBSR mount option
- cifs.conf: Remove cifs.conf
- CP-30167: handle changed blkback kthread notification

* Wed Jan 23 2019 Mark Syms <mark.syms@citrix.com> - 1.37.0-1
- CA-285844: update mpathcount so that it can remove multipath information as well as add it
- CA-293816: convert OSError to CommandException
- CA-293816: make _clonecleanup safer
- CA-293816: stop and rollback earlier in case of errors

* Tue Jan 08 2019 Mark Syms <mark.syms@citrix.com> - 1.36.0-1
- Update MAX_VHD_SIZE to 2088960MiB (2040GiB).

* Wed Nov 28 2018 Mark Syms <mark.syms@citrix.com> - 1.35.0-1
- CA-303252 Generalise the pipe kicker
- CA-303252 Make the multipath count a kickable socket service
- CA-302773: move import of plugins until we need it.

* Mon Nov 26 2018 Tim Smith <tim.smith@citrix.com> - 1.34.0-2.0
- CA-303252 update mpathcount to use the kickpipe trigger

* Wed Nov 21 2018 Mark Syms <mark.syms@citrix.com> - 1.34.0-1
- Revert "CP-27709: suppress error if blkdiscard fails on full provisioned lun"

* Fri Nov 16 2018 Mark Syms <mark.syms@citrix.com> - 1.33.0-1
- CP-27709: suppress error if blkdiscard fails on full provisioned lun
- CP-29603: load plugins for key discovery
- CP-29688:encryption key lookup plugin
- CP-29688: Install the test plugin
- CP-29689: Integrate encryption key lookup into Storage Manager
- CP-29755: Implement VDI.create for encrypted VDIs
- If key_hash is present in sm_config then assign to variable
- CP-29778: detect encrypted VHDs during SR scan
- keymanagerutil: generate completely random keys & store them in base64
- Added alphanumeric key generator and removed key field from json
- CA-302505: Add key_hash to sm_config of snapshots if it exists
- CA-302770: Added key_hash key to sm_config_keep
- CP-29955: pass VDI UUID too to key lookup plugin
- CP-29955: Log failures in key lookup plugins

* Fri Nov 09 2018 Mark Syms <mark.syms@citrix.com> - 1.32.0-1
- CA-286144: add usb-scan systemd units
- CA-302514 increase default NFS timeouts

* Thu Nov  1 2018 Mark Syms <mark.syms@citrix.com> - 1.31.0-1.0
- CA-297628: Tweak mpath_dmp.py for using device-mapper-multipath-0.4.9
- Add versioned dependency for LVM2

* Tue Oct 30 2018 Liang Dai <liang.dai1@citrix.com> - 1.30.0-1
- CA-294319: CLI command sr-create failed: Error code: SR_BACKEND_FAILURE_77

* Mon Oct 15 2018 Mark Syms <mark.syms@citrix.com> - 1.29.0-1
- Remove obsolete 39-multipath.rules file from install rules
- CA-296534: if we give up on snapshot-coalesce, don't fall through to live coalesce

* Tue Oct 09 2018 Mark Syms <mark.syms@citrix.com> - 1.28.0-1
- CP-28924: Declare thin provisioning capability for file based SRs

* Mon Oct 01 2018 Mark Syms <mark.syms@citrix.com> - 1.27.0-1
- CA-292588 Add debug to header checking
- CA-297698 improve assert message

* Fri Sep 07 2018 Mark Syms <mark.syms@citrix.com> - 1.26.0-1
- CA-247723: Use fuser to report on who has the device open
- CA-295775 Fix handling of multipath events
- CA-295775 Escape from systemd-udevd's control group

* Tue Aug 14 2018 Mark Syms <mark.syms@citrix.com> - 1.25.0-1
- CA-294975: ensure chap settings are removed from discovery db when not used
- CA-295846: call vgs with --readonly
- CA-295861: extract processname correctly when there are no arguments

* Wed Jul 25 2018 Mark Syms <mark.syms@citrix.com> - 1.24.0-2.0
- Remove obsolete LVM config overrides, now in LVM package

* Mon Jul 16 2018 Mark Syms <mark.syms@citrix.com> - 1.24.0-1
- CA-292144 Avoid having an invalid leaf while taking a snapshot

* Fri Jun 29 2018 Mark Syms <mark.syms@citrix.com> - 1.23.0-1
- CA-292268: Retry tap-ctl.Spawn on failure
- Blacklist nbd devices

* Mon Jun 25 2018 Mark Syms <mark.syms@citrix.com> - 1.22.0-1
- CA-247723: extend timeout and log lsof if still busy afterwards

* Mon Jun 18 2018 Mark Syms <mark.syms@citrix.com> - 1.21.0-1
- CA-290491: do not leaf coalesce VDIs with allow_caching=true
- Add LIO-ORG iscsi device configuration
- Add RBD devices to blacklist
- CA-292103: do not scan for and clear signatures in new volumes

* Fri May 25 2018 marksy <mark.syms@citrix.com> - 1.20.0-1.0
- CA-247723: check lsof when EBUSY on device
- CA-287511: add ENOENT to acceptable IO retry errors in VDI load to avoid race
- CA-247723: refactor open exclusive and allow a single shot retry to counter new device tool race
- CA-277616: add retry into pathexists to diagnose underlying issue
- CA-288738: add dependency on multipathd.service
- CA-289543: get mpathcount to return the GFS2 multipath count
- CP-27874: Failed iSCSI paths are not reconnected to automatically
- CA-286622: fix logging issue
- CA-288100: in case the VDI is removed in between
- CA-288222: deactivate LV on slaves before changing the LVM layout
- CA-289979: Refine ENOENT error handling while deleting VDI

* Fri May 25 2018 marksy <mark.syms@citrix.com> - 1.19.0-1.0
- Release 1.19.0

* Tue Apr 17 2018 marksy <mark.syms@citrix.com> - 1.18.0-1.31
- CA-287884: reuse existing session in _get_pool_config
- CA-287883: Refresh CBT log LV on slave after snapshot

* Tue Apr 10 2018 marksy <mark.syms@citrix.com> - 1.18.0-1.30
- CA-283724: Don't attach CBT log when VDI attached in RO mode
- CA-274386: Ensure that get_supported_nfs_versions always returns a list
- CA-287504: Import Rackspace fix to Delete LUN on detach of RawISCSI
- CA-247723: add log trace for error on exclusive open to track reason
- CA-287286: correct error logging message read not write
- CA-277128: Remove broken RRD code from SM

* Tue Mar 27 2018 marksy <mark.syms@citrix.com> - 1.18.0-1.29
- CA-274822: SR-detach fails with parameter errors(add extra logs)
- CA-268337: have resetvdis.py request the GC abort before acquiring locks
- update series with upstream commit ids

* Fri Feb 16 2018 marksy <mark.syms@citrix.com> - 1.18.0-1.28
- Actually remove the patches which are now on github
- CA-267460: Make device multipath eligibility check more robust
- CA-273731: call _testHost before trying to mount ISO SR NFS share
- CA-283272: Skip multipath validity check if device is not up yet
- CA-283207: Modify mpathcount script to work for GFS2 SRs

* Tue Jan 30 2018 Mark Syms <mark.syms@citrix.com> - 1.18.0-1.27
- Release version 1.18.0

* Tue Jan 30 2018 marksy <mark.syms@citrix.com> - 1.17.1-1.26
- Move patches to github, update series and context in patches
- Merge CBT upstream, move patches and make minor corrections
- Update series with upstream commit ids
- Rationalise installation of pip packages
- Move the rest of Inverness patches to GH and update series references

* Wed Jan 10 2018 marksy <mark.syms@citrix.com> - 1.17.1-1.25
- CA-274584: this fixes reboot issues with iscsi sessions
- CA-276751: Make sure there are no left-overs in wwids file
- CA-277346: Fix flawed parsing of /proc/<pid>/cmdline, split on NUL

* Tue Dec 12 2017 marksy <mark.syms@citrix.com> - 1.17.1-1.24
- CA-261907: cleanup refcounts when deleting unused volume
- CA-276601: update patch with correct ticket number

* Wed Dec 06 2017 marksy <mark.syms@citrix.com> - 1.17.1-1.23
- CA-270011: Handle snapshotting a snapshot in a CBT chain
- Redo unit tests helpers for CBT chain setup and verification
- CA-274115: Handle RAW VDIs when getting block tracking status
- CA-257740: fix HA broken for NFS

* Tue Oct 31 2017 marksy <mark.syms@citrix.com> - 1.17.1-1.22
- CA-268695: Do not strip bitmap strings
- CA-269654: Make tapdisk-unpause CBT aware
- CA-269988: Remove VDI from MGT metadata on data-destroy
- CA-269652: Live disk is not paused before bitmap coalesce on snapshot delete

* Wed Oct 25 2017 marksy <mark.syms@citrix.com> - 1.17.1-1.21
- CA-267339: Race conditions when activating-deactiving cbtlog files
- CA-267032: add ESRCH to list of acceptable errors in pid search
- CP-24532: trigger pusb scan
- CP-24548: set usb path for VDI
- CP-25157: refine document of get_usb_node

* Thu Oct 19 2017 marksy <mark.syms@citrix.com> - 1.17.1-1.20
- CA-269013: Check SR capability before querying CBT status
- CA-264210: Intellicache only supports a single base disk with deltas
- CA-269653: Make CBT changes only for user created snapshots

* Mon Oct 16 2017 marksy <mark.syms@citrix.com> - 1.17.1-1.19
- CA-269166: remove bare print from error path

* Thu Oct 12 2017 marksy <mark.syms@citrix.com> - 1.17.1-1.18
- CA-255945: fix race on mkdir
- CP-24279: Use autospec=True on mocks for unit test
- CA-267352: Update local state of VDI after XAPI update
- CP-23681: [Unit test] Test snapshot creation on CBT VDI when OOS
- CP-23549: Make VDI._db_update use current CBT state of disk
- CP-25002: Update XAPI db with CBT state on snapshot

* Tue Oct 03 2017 marksy <mark.syms@citrix.com> - 1.17.1-xs.1+1.17
- CP-24893: test coverage improvements for refcount
- Reenable CP-23549__Update_VDI_CBT_status_on_SR_scan

* Wed Sep 27 2017 marksy <mark.syms@citrix.com> - 1.17.1-xs.1+1.16
- CP-23557: Extend ISOSR unit tests for SMB protocol
- CP-23535: Extend tap-ctl create to consdier CBT parameters
- CA-265461: Exclude source vdi whilst calculating changed blocks
- CP-22030: Unit tests for export-changed-blocks API
- CP-23547: On cbt error disable CBT and generate error for XenCenter
- CP-23405: Support calculation of changed blocks for resized VDIs
- CP-24536: Add support for CBT-specific messages to xapi and SM
- CP-24566: Change export_changed_blocks to list_changed_blocks
- CP-24593: Remove changes unrelated to CBT from patch introduced for CP-23919
- CP-24592: Resize in VDI should remain unimplemented
