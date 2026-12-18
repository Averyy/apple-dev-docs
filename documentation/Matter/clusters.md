# Clusters

**Framework**: Matter  
**Role**: API Collection

Interact with groups of related functionality that Matter accessories expose.

## Overview

A cluster defines data and a set of related commands that operate on that data. For example, a temperature sensor exposes the Temperature Measurement cluster that provides ambient temperature. A door lock exposes the Door Lock cluster that provides the state of the lock, as well as commands to lock, unlock, and add access codes.

## Topics

### Interacting with the Application Launcher cluster
- [struct MTRApplicationLauncherFeature](./mtrapplicationlauncherfeature.md)
- [class MTRBaseClusterApplicationLauncher](./mtrbaseclusterapplicationlauncher.md)
  An interface for launching apps on a video player device such as a TV.
- [class MTRApplicationLauncherClusterApplicationEPStruct](./mtrapplicationlauncherclusterapplicationepstruct.md)
- [class MTRApplicationLauncherClusterApplicationStruct](./mtrapplicationlauncherclusterapplicationstruct.md)
- [class MTRApplicationLauncherClusterHideAppParams](./mtrapplicationlauncherclusterhideappparams.md)
  The parameters of the Hide App command in the Application Launcher cluster, which hides an app.
- [class MTRApplicationLauncherClusterLaunchAppParams](./mtrapplicationlauncherclusterlaunchappparams.md)
  The parameters of the Launch App command in the Application Launcher cluster, which launches an app with optional data.
- [class MTRApplicationLauncherClusterLauncherResponseParams](./mtrapplicationlauncherclusterlauncherresponseparams.md)
  The response that the Launch App, Stop App, and Hide App commands in the Application Launcher cluster return, with a status and optional data.
- [class MTRApplicationLauncherClusterStopAppParams](./mtrapplicationlauncherclusterstopappparams.md)
  The parameters of the Stop App command in the Application Launcher cluster, which stops an app if it’s running.
- [class MTRApplicationLauncherClusterApplication](./mtrapplicationlauncherclusterapplication.md)
- [class MTRApplicationLauncherClusterApplicationEP](./mtrapplicationlauncherclusterapplicationep.md)
### Interacting with the Content Launcher cluster
- [enum MTRContentLauncherContentLaunchStatus](./mtrcontentlaunchercontentlaunchstatus.md)
- [struct MTRContentLauncherFeature](./mtrcontentlauncherfeature.md)
- [enum MTRContentLauncherMetricType](./mtrcontentlaunchermetrictype.md)
- [enum MTRContentLauncherParameter](./mtrcontentlauncherparameter.md)
- [struct MTRContentLauncherSupportedStreamingProtocol](./mtrcontentlaunchersupportedstreamingprotocol.md)
- [class MTRBaseClusterContentLauncher](./mtrbaseclustercontentlauncher.md)
  An interface for launching content on a media player device such as a TV or speaker.
- [class MTRContentLauncherClusterAdditionalInfoStruct](./mtrcontentlauncherclusteradditionalinfostruct.md)
- [class MTRContentLauncherClusterBrandingInformationStruct](./mtrcontentlauncherclusterbrandinginformationstruct.md)
- [class MTRContentLauncherClusterContentSearchStruct](./mtrcontentlauncherclustercontentsearchstruct.md)
- [class MTRContentLauncherClusterDimensionStruct](./mtrcontentlauncherclusterdimensionstruct.md)
- [class MTRContentLauncherClusterAdditionalInfo](./mtrcontentlauncherclusteradditionalinfo.md)
- [class MTRContentLauncherClusterBrandingInformation](./mtrcontentlauncherclusterbrandinginformation.md)
- [class MTRContentLauncherClusterContentSearch](./mtrcontentlauncherclustercontentsearch.md)
- [class MTRContentLauncherClusterDimension](./mtrcontentlauncherclusterdimension.md)
### Interacting with the Pump Configuration and Control cluster
- [struct MTRPumpConfigurationAndControlPumpStatus](./mtrpumpconfigurationandcontrolpumpstatus.md)
- [struct MTRPumpConfigurationAndControlFeature](./mtrpumpconfigurationandcontrolfeature.md)
- [struct MTRPumpConfigurationAndControlPumpFeature](./mtrpumpconfigurationandcontrolpumpfeature.md)
- [struct MTRPumpConfigurationAndControlPumpStatusBitmap](./mtrpumpconfigurationandcontrolpumpstatusbitmap.md)
- [class MTRPumpConfigurationAndControlClusterAirDetectionEvent](./mtrpumpconfigurationandcontrolclusterairdetectionevent.md)
- [class MTRPumpConfigurationAndControlClusterDryRunningEvent](./mtrpumpconfigurationandcontrolclusterdryrunningevent.md)
- [class MTRPumpConfigurationAndControlClusterElectronicFatalFailureEvent](./mtrpumpconfigurationandcontrolclusterelectronicfatalfailureevent.md)
- [class MTRPumpConfigurationAndControlClusterElectronicNonFatalFailureEvent](./mtrpumpconfigurationandcontrolclusterelectronicnonfatalfailureevent.md)
- [class MTRPumpConfigurationAndControlClusterElectronicTemperatureHighEvent](./mtrpumpconfigurationandcontrolclusterelectronictemperaturehighevent.md)
- [class MTRPumpConfigurationAndControlClusterGeneralFaultEvent](./mtrpumpconfigurationandcontrolclustergeneralfaultevent.md)
- [class MTRPumpConfigurationAndControlClusterLeakageEvent](./mtrpumpconfigurationandcontrolclusterleakageevent.md)
- [class MTRPumpConfigurationAndControlClusterMotorTemperatureHighEvent](./mtrpumpconfigurationandcontrolclustermotortemperaturehighevent.md)
- [class MTRPumpConfigurationAndControlClusterPowerMissingPhaseEvent](./mtrpumpconfigurationandcontrolclusterpowermissingphaseevent.md)
- [class MTRPumpConfigurationAndControlClusterPumpBlockedEvent](./mtrpumpconfigurationandcontrolclusterpumpblockedevent.md)
- [class MTRPumpConfigurationAndControlClusterPumpMotorFatalFailureEvent](./mtrpumpconfigurationandcontrolclusterpumpmotorfatalfailureevent.md)
- [class MTRPumpConfigurationAndControlClusterSensorFailureEvent](./mtrpumpconfigurationandcontrolclustersensorfailureevent.md)
- [class MTRPumpConfigurationAndControlClusterSupplyVoltageHighEvent](./mtrpumpconfigurationandcontrolclustersupplyvoltagehighevent.md)
- [class MTRPumpConfigurationAndControlClusterSupplyVoltageLowEvent](./mtrpumpconfigurationandcontrolclustersupplyvoltagelowevent.md)
- [class MTRPumpConfigurationAndControlClusterSystemPressureHighEvent](./mtrpumpconfigurationandcontrolclustersystempressurehighevent.md)
- [class MTRPumpConfigurationAndControlClusterSystemPressureLowEvent](./mtrpumpconfigurationandcontrolclustersystempressurelowevent.md)
- [class MTRPumpConfigurationAndControlClusterTurbineOperationEvent](./mtrpumpconfigurationandcontrolclusterturbineoperationevent.md)
### Interacting with the Level Control cluster
- [class MTRBaseClusterLevelControl](./mtrbaseclusterlevelcontrol.md)
  An interface for controlling devices with a settable level between fully on and fully off.
- [struct MTRLevelControlFeature](./mtrlevelcontrolfeature.md)
- [enum MTRLevelControlMoveMode](./mtrlevelcontrolmovemode.md)
- [struct MTRLevelControlOptions](./mtrlevelcontroloptions.md)
- [enum MTRLevelControlStepMode](./mtrlevelcontrolstepmode.md)
- [class MTRLevelControlClusterMoveParams](./mtrlevelcontrolclustermoveparams.md)
  The parameters of the Move command in the Level Control cluster, which moves the level of a device up or down at a specified rate.
- [class MTRLevelControlClusterMoveToClosestFrequencyParams](./mtrlevelcontrolclustermovetoclosestfrequencyparams.md)
  The parameters of the Move To Closest Frequency command in the Level Control cluster, which changes a device’s frequency to a close match.
- [class MTRLevelControlClusterMoveToLevelParams](./mtrlevelcontrolclustermovetolevelparams.md)
  The parameters of the Move To Level command in the Level Control cluster, which moves a device to a specified level.
- [class MTRLevelControlClusterMoveToLevelWithOnOffParams](./mtrlevelcontrolclustermovetolevelwithonoffparams.md)
  The parameters of the Move To Level With On Off command in the Level Control cluster, which also updates whether a device is on or off.
- [class MTRLevelControlClusterMoveWithOnOffParams](./mtrlevelcontrolclustermovewithonoffparams.md)
  The parameters of the Move With On Off command in the Level Control cluster, which also updates whether a device is on or off.
- [class MTRLevelControlClusterStepParams](./mtrlevelcontrolclusterstepparams.md)
  The parameters of the Step command in the Level Control cluster, which changes the level of a device up or down by a specified step size.
- [class MTRLevelControlClusterStepWithOnOffParams](./mtrlevelcontrolclusterstepwithonoffparams.md)
  The parameters of the Step With On Off command in the Level Control cluster, which also updates whether a device is on or off.
- [class MTRLevelControlClusterStopParams](./mtrlevelcontrolclusterstopparams.md)
  The parameters of the Stop command in the Level Control cluster, which stops a level change that’s in progress.
- [class MTRLevelControlClusterStopWithOnOffParams](./mtrlevelcontrolclusterstopwithonoffparams.md)
  The parameters of the Stop With On Off command in the Level Control cluster, which stops a level change that’s in progress.
### Interacting with the Switch cluster
- [class MTRSwitchClusterMultiPressOngoingEvent](./mtrswitchclustermultipressongoingevent.md)
- [class MTRSwitchClusterShortReleaseEvent](./mtrswitchclustershortreleaseevent.md)
- [class MTRSwitchClusterSwitchLatchedEvent](./mtrswitchclusterswitchlatchedevent.md)
- [class MTRSwitchClusterInitialPressEvent](./mtrswitchclusterinitialpressevent.md)
- [class MTRSwitchClusterLongPressEvent](./mtrswitchclusterlongpressevent.md)
- [class MTRSwitchClusterLongReleaseEvent](./mtrswitchclusterlongreleaseevent.md)
- [class MTRSwitchClusterMultiPressCompleteEvent](./mtrswitchclustermultipresscompleteevent.md)
### Interacting with the On Off cluster
- [struct MTROnOffControl](./mtronoffcontrol.md)
- [struct MTROnOffFeature](./mtronofffeature.md)
- [class MTROnOffClusterOffParams](./mtronoffclusteroffparams.md)
  The parameters of the Off command in the On/Off cluster, which turns a device off.
- [class MTROnOffClusterOffWithEffectParams](./mtronoffclusteroffwitheffectparams.md)
  The parameters of the Off With Effect command in the On/Off cluster, which turns a device off with an enhanced fading effect.
- [class MTROnOffClusterOnParams](./mtronoffclusteronparams.md)
  The parameters of the On command in the On/Off cluster, which turns a device on.
- [class MTROnOffClusterOnWithRecallGlobalSceneParams](./mtronoffclusteronwithrecallglobalsceneparams.md)
  The parameters of the On With Recall Global Scene command in the On/Off cluster, which restores the settings a device had when it turned off.
- [class MTROnOffClusterOnWithTimedOffParams](./mtronoffclusteronwithtimedoffparams.md)
  The parameters of the On With Timed Off command in the On/Off cluster, which turns a device on for a specific duration.
- [class MTROnOffClusterToggleParams](./mtronoffclustertoggleparams.md)
  The parameters of the Toggle command in the On/Off cluster, which switches a device between its on and off states.
### Interacting with the Door Lock cluster
- [enum MTRDoorLockAlarmCode](./mtrdoorlockalarmcode.md)
- [enum MTRDoorLockCredentialRule](./mtrdoorlockcredentialrule.md)
- [enum MTRDoorLockCredentialType](./mtrdoorlockcredentialtype.md)
- [enum MTRDoorLockDataOperationType](./mtrdoorlockdataoperationtype.md)
- [enum MTRDoorLockDlLockState](./mtrdoorlockdllockstate.md)
- [enum MTRDoorLockDlLockType](./mtrdoorlockdllocktype.md)
- [enum MTRDoorLockDlStatus](./mtrdoorlockdlstatus.md)
- [enum MTRDoorLockDoorState](./mtrdoorlockdoorstate.md)
- [enum MTRDoorLockLockDataType](./mtrdoorlocklockdatatype.md)
- [enum MTRDoorLockLockOperationType](./mtrdoorlocklockoperationtype.md)
- [enum MTRDoorLockOperatingMode](./mtrdoorlockoperatingmode.md)
- [enum MTRDoorLockOperationError](./mtrdoorlockoperationerror.md)
- [enum MTRDoorLockOperationSource](./mtrdoorlockoperationsource.md)
- [enum MTRDoorLockUserStatus](./mtrdoorlockuserstatus.md)
- [enum MTRDoorLockUserType](./mtrdoorlockusertype.md)
- [struct MTRDoorLockDayOfWeek](./mtrdoorlockdayofweek.md)
- [struct MTRDoorLockDaysMaskMap](./mtrdoorlockdaysmaskmap.md)
- [struct MTRDoorLockDlCredentialRuleMask](./mtrdoorlockdlcredentialrulemask.md)
- [struct MTRDoorLockDlCredentialRulesSupport](./mtrdoorlockdlcredentialrulessupport.md)
- [struct MTRDoorLockDlDefaultConfigurationRegister](./mtrdoorlockdldefaultconfigurationregister.md)
- [struct MTRDoorLockDlKeypadOperationEventMask](./mtrdoorlockdlkeypadoperationeventmask.md)
- [struct MTRDoorLockDlKeypadProgrammingEventMask](./mtrdoorlockdlkeypadprogrammingeventmask.md)
- [struct MTRDoorLockDlLocalProgrammingFeatures](./mtrdoorlockdllocalprogrammingfeatures.md)
- [struct MTRDoorLockDlManualOperationEventMask](./mtrdoorlockdlmanualoperationeventmask.md)
- [struct MTRDoorLockDlRFIDOperationEventMask](./mtrdoorlockdlrfidoperationeventmask.md)
- [struct MTRDoorLockDlRFIDProgrammingEventMask](./mtrdoorlockdlrfidprogrammingeventmask.md)
- [struct MTRDoorLockDlRemoteOperationEventMask](./mtrdoorlockdlremoteoperationeventmask.md)
- [struct MTRDoorLockDlRemoteProgrammingEventMask](./mtrdoorlockdlremoteprogrammingeventmask.md)
- [struct MTRDoorLockDlSupportedOperatingModes](./mtrdoorlockdlsupportedoperatingmodes.md)
- [struct MTRDoorLockFeature](./mtrdoorlockfeature.md)
- [class MTRBaseClusterDoorLock](./mtrbaseclusterdoorlock.md)
  An interface to a generic way to secure a door.
- [class MTRDoorLockClusterLockOperationEvent](./mtrdoorlockclusterlockoperationevent.md)
- [class MTRDoorLockClusterLockUserChangeEvent](./mtrdoorlockclusterlockuserchangeevent.md)
- [class MTRDoorLockClusterSetCredentialParams](./mtrdoorlockclustersetcredentialparams.md)
  The parameters of the Set Credential command in the Door Lock cluster, which sets a credential, such as a PIN or fingerprint, for a user.
- [class MTRDoorLockClusterSetCredentialResponseParams](./mtrdoorlockclustersetcredentialresponseparams.md)
  The response that the Set Credential command in the Door Lock cluster returns, which reports the status of setting the credential.
- [class MTRDoorLockClusterSetHolidayScheduleParams](./mtrdoorlockclustersetholidayscheduleparams.md)
  The parameters of the Set Holiday Schedule command in the Door Lock cluster, which sets a holiday schedule’s times and operating mode.
- [class MTRDoorLockClusterSetUserParams](./mtrdoorlockclustersetuserparams.md)
  The parameters of the Set User command in the Door Lock cluster, which sets a user’s name, status, type, and credential rule on the lock.
- [class MTRDoorLockClusterSetWeekDayScheduleParams](./mtrdoorlockclustersetweekdayscheduleparams.md)
  The parameters of the Set Week Day Schedule command in the Door Lock cluster, which sets a weekly repeating schedule for a user.
- [class MTRDoorLockClusterSetYearDayScheduleParams](./mtrdoorlockclustersetyeardayscheduleparams.md)
  The parameters of the Set Year Day Schedule command in the Door Lock cluster, which sets a schedule with local start and end times for a user.
- [class MTRDoorLockClusterUnlockDoorParams](./mtrdoorlockclusterunlockdoorparams.md)
  The parameters of the Unlock Door command in the Door Lock cluster, which unlocks the door.
- [class MTRDoorLockClusterUnlockWithTimeoutParams](./mtrdoorlockclusterunlockwithtimeoutparams.md)
  The parameters of the Unlock With Timeout command in the Door Lock cluster, which unlocks the door with a timeout.
- [class MTRElectricalMeasurementClusterGetMeasurementProfileCommandParams](./mtrelectricalmeasurementclustergetmeasurementprofilecommandparams.md)
  The parameters of the Get Measurement Profile command in the Electrical Measurement cluster, which retrieves a measurement profile for an attribute.
- [class MTRDoorLockClusterGetUserParams](./mtrdoorlockclustergetuserparams.md)
  The parameters of the Get User command in the Door Lock cluster, which retrieves a user from the lock.
- [class MTRDoorLockClusterGetUserResponseParams](./mtrdoorlockclustergetuserresponseparams.md)
  The response that the Get User command in the Door Lock cluster returns, which carries a user’s name, status, type, and credentials.
- [class MTRDoorLockClusterGetWeekDayScheduleParams](./mtrdoorlockclustergetweekdayscheduleparams.md)
  The parameters of the Get Week Day Schedule command in the Door Lock cluster, which retrieves a weekly repeating schedule for a user.
- [class MTRDoorLockClusterGetWeekDayScheduleResponseParams](./mtrdoorlockclustergetweekdayscheduleresponseparams.md)
  The response that the Get Week Day Schedule command in the Door Lock cluster returns, which carries a user’s weekly repeating schedule.
- [class MTRDoorLockClusterGetYearDayScheduleParams](./mtrdoorlockclustergetyeardayscheduleparams.md)
  The parameters of the Get Year Day Schedule command in the Door Lock cluster, which retrieves a year day schedule for a user.
- [class MTRDoorLockClusterGetYearDayScheduleResponseParams](./mtrdoorlockclustergetyeardayscheduleresponseparams.md)
  The response that the Get Year Day Schedule command in the Door Lock cluster returns, which carries a schedule’s local start and end times.
- [class MTRDoorLockClusterLockDoorParams](./mtrdoorlockclusterlockdoorparams.md)
  The parameters of the Lock Door command in the Door Lock cluster, which locks the door.
- [class MTRDoorLockClusterLockOperationErrorEvent](./mtrdoorlockclusterlockoperationerrorevent.md)
- [class MTRDoorLockClusterClearYearDayScheduleParams](./mtrdoorlockclusterclearyeardayscheduleparams.md)
  The parameters of the Clear Year Day Schedule command in the Door Lock cluster, which clears one or all of a user’s year day schedules.
- [class MTRDoorLockClusterCredentialStruct](./mtrdoorlockclustercredentialstruct.md)
- [class MTRDoorLockClusterDoorLockAlarmEvent](./mtrdoorlockclusterdoorlockalarmevent.md)
- [class MTRDoorLockClusterDoorStateChangeEvent](./mtrdoorlockclusterdoorstatechangeevent.md)
- [class MTRDoorLockClusterGetCredentialStatusParams](./mtrdoorlockclustergetcredentialstatusparams.md)
  The parameters of the Get Credential Status command in the Door Lock cluster, which retrieves the status of a credential by index.
- [class MTRDoorLockClusterGetCredentialStatusResponseParams](./mtrdoorlockclustergetcredentialstatusresponseparams.md)
  The response that the Get Credential Status command in the Door Lock cluster returns, which reports whether a credential exists and its user.
- [class MTRDoorLockClusterGetHolidayScheduleParams](./mtrdoorlockclustergetholidayscheduleparams.md)
  The parameters of the Get Holiday Schedule command in the Door Lock cluster, which retrieves the holiday schedule at an index.
- [class MTRDoorLockClusterGetHolidayScheduleResponseParams](./mtrdoorlockclustergetholidayscheduleresponseparams.md)
  The response that the Get Holiday Schedule command in the Door Lock cluster returns, which carries a holiday schedule’s times and operating mode.
- [class MTRDoorLockClusterClearCredentialParams](./mtrdoorlockclusterclearcredentialparams.md)
  The parameters of the Clear Credential command in the Door Lock cluster, which clears one credential, all of one type, or all credentials.
- [class MTRDoorLockClusterClearHolidayScheduleParams](./mtrdoorlockclusterclearholidayscheduleparams.md)
  The parameters of the Clear Holiday Schedule command in the Door Lock cluster, which clears one or all holiday schedules.
- [class MTRDoorLockClusterClearUserParams](./mtrdoorlockclusterclearuserparams.md)
  The parameters of the Clear User command in the Door Lock cluster, which clears one or all users.
- [class MTRDoorLockClusterClearWeekDayScheduleParams](./mtrdoorlockclusterclearweekdayscheduleparams.md)
  The parameters of the Clear Week Day Schedule command in the Door Lock cluster, which clears one or all of a user’s weekly schedules.
- [struct MTRDoorLockDlDaysMaskMap](./mtrdoorlockdldaysmaskmap.md)
### Interacting with the Thermostat cluster
- [struct MTRThermostatModeForSequence](./mtrthermostatmodeforsequence.md)
- [struct MTRThermostatDayOfWeek](./mtrthermostatdayofweek.md)
- [class MTRBaseClusterThermostat](./mtrbaseclusterthermostat.md)
  An interface for configuring and controlling the functionality of a thermostat.
- [class MTRThermostatClusterClearWeeklyScheduleParams](./mtrthermostatclusterclearweeklyscheduleparams.md)
  The parameters of the Clear Weekly Schedule command in the Thermostat cluster, which clears the weekly schedule.
- [class MTRThermostatClusterGetWeeklyScheduleParams](./mtrthermostatclustergetweeklyscheduleparams.md)
  The parameters of the Get Weekly Schedule command in the Thermostat cluster, which requests the weekly schedule for specific days.
- [class MTRThermostatClusterGetWeeklyScheduleResponseParams](./mtrthermostatclustergetweeklyscheduleresponseparams.md)
  The response that the Get Weekly Schedule command in the Thermostat cluster returns, which carries the requested schedule transitions.
- [class MTRThermostatClusterSetWeeklyScheduleParams](./mtrthermostatclustersetweeklyscheduleparams.md)
  The parameters of the Set Weekly Schedule command in the Thermostat cluster, which updates the weekly setpoint schedule.
- [class MTRThermostatClusterSetpointRaiseLowerParams](./mtrthermostatclustersetpointraiselowerparams.md)
  The parameters of the Setpoint Raise Lower command in the Thermostat cluster, which adjusts the heating setpoint, cooling setpoint, or both.
- [class MTRThermostatClusterThermostatScheduleTransition](./mtrthermostatclusterthermostatscheduletransition.md)
### Interacting with the Wi-Fi Network Diagnostics cluster
- [class MTRBaseClusterWiFiNetworkDiagnostics](./mtrbaseclusterwifinetworkdiagnostics.md)
  An interface to the Wi-Fi network diagnostic metrics that a node provides for diagnosing problems.
- [class MTRWiFiNetworkDiagnosticsClusterAssociationFailureEvent](./mtrwifinetworkdiagnosticsclusterassociationfailureevent.md)
- [class MTRWiFiNetworkDiagnosticsClusterConnectionStatusEvent](./mtrwifinetworkdiagnosticsclusterconnectionstatusevent.md)
- [class MTRWiFiNetworkDiagnosticsClusterDisconnectionEvent](./mtrwifinetworkdiagnosticsclusterdisconnectionevent.md)
- [class MTRWiFiNetworkDiagnosticsClusterResetCountsParams](./mtrwifinetworkdiagnosticsclusterresetcountsparams.md)
  The parameters of the Reset Counts command in the Wi-Fi Network Diagnostics cluster, which resets the beacon and packet counts.
- [struct MTRWiFiNetworkDiagnosticsFeature](./mtrwifinetworkdiagnosticsfeature.md)
- [enum MTRWiFiNetworkDiagnosticsAssociationFailureCause](./mtrwifinetworkdiagnosticsassociationfailurecause.md)
- [enum MTRWiFiNetworkDiagnosticsConnectionStatus](./mtrwifinetworkdiagnosticsconnectionstatus.md)
- [enum MTRWiFiNetworkDiagnosticsSecurityType](./mtrwifinetworkdiagnosticssecuritytype.md)
- [enum MTRWiFiNetworkDiagnosticsWiFiVersion](./mtrwifinetworkdiagnosticswifiversion.md)
- [enum MTRWiFiNetworkDiagnosticsWiFiConnectionStatus](./mtrwifinetworkdiagnosticswificonnectionstatus.md)
- [enum MTRWiFiNetworkDiagnosticsWiFiVersionType](./mtrwifinetworkdiagnosticswifiversiontype.md)
### Interacting with the Window Covering cluster
- [class MTRBaseClusterWindowCovering](./mtrbaseclusterwindowcovering.md)
  An interface for controlling and adjusting automatic window coverings.
- [struct MTRWindowCoveringConfigStatus](./mtrwindowcoveringconfigstatus.md)
- [enum MTRWindowCoveringEndProductType](./mtrwindowcoveringendproducttype.md)
- [struct MTRWindowCoveringFeature](./mtrwindowcoveringfeature.md)
- [struct MTRActionsCommandBits](./mtractionscommandbits.md)
- [struct MTRWindowCoveringMode](./mtrwindowcoveringmode.md)
- [struct MTRWindowCoveringOperationalStatus](./mtrwindowcoveringoperationalstatus.md)
- [struct MTRWindowCoveringSafetyStatus](./mtrwindowcoveringsafetystatus.md)
- [enum MTRWindowCoveringType](./mtrwindowcoveringtype.md)
- [class MTRWindowCoveringClusterDownOrCloseParams](./mtrwindowcoveringclusterdownorcloseparams.md)
  The parameters of the Down Or Close command in the Window Covering cluster, which moves the covering to its installed closed limits.
- [class MTRWindowCoveringClusterGoToLiftPercentageParams](./mtrwindowcoveringclustergotoliftpercentageparams.md)
  The parameters of the Go To Lift Percentage command in the Window Covering cluster, which sets the lift position of the covering as a percentage.
- [class MTRWindowCoveringClusterGoToLiftValueParams](./mtrwindowcoveringclustergotoliftvalueparams.md)
  The parameters of the Go To Lift Value command in the Window Covering cluster, which moves the covering to an absolute lift position.
- [class MTRWindowCoveringClusterGoToTiltPercentageParams](./mtrwindowcoveringclustergototiltpercentageparams.md)
  The parameters of the Go To Tilt Percentage command in the Window Covering cluster, which sets the tilt position of the covering as a percentage.
- [class MTRWindowCoveringClusterGoToTiltValueParams](./mtrwindowcoveringclustergototiltvalueparams.md)
  The parameters of the Go To Tilt Value command in the Window Covering cluster, which moves the covering to an absolute tilt position.
- [class MTRWindowCoveringClusterStopMotionParams](./mtrwindowcoveringclusterstopmotionparams.md)
  The parameters of the Stop Motion command in the Window Covering cluster, which stops any movement of the covering.
- [class MTRWindowCoveringClusterUpOrOpenParams](./mtrwindowcoveringclusteruporopenparams.md)
  The parameters of the Up Or Open command in the Window Covering cluster, which moves the covering to its installed open limits.
### Interacting with the Power Source cluster
- [struct MTRPowerSourceFeature](./mtrpowersourcefeature.md)
- [class MTRPowerSourceClusterBatChargeFaultChangeEvent](./mtrpowersourceclusterbatchargefaultchangeevent.md)
- [class MTRPowerSourceClusterBatFaultChangeEvent](./mtrpowersourceclusterbatfaultchangeevent.md)
- [class MTRPowerSourceClusterWiredFaultChangeEvent](./mtrpowersourceclusterwiredfaultchangeevent.md)
- [class MTRPowerSourceClusterBatFaultChangeType](./mtrpowersourceclusterbatfaultchangetype.md)
- [class MTRPowerSourceClusterBatChargeFaultChangeType](./mtrpowersourceclusterbatchargefaultchangetype.md)
- [class MTRPowerSourceClusterWiredFaultChangeType](./mtrpowersourceclusterwiredfaultchangetype.md)
### Interacting with the Thread Network Diagnostics cluster
- [enum MTRThreadNetworkDiagnosticsConnectionStatus](./mtrthreadnetworkdiagnosticsconnectionstatus.md)
- [struct MTRThreadNetworkDiagnosticsFeature](./mtrthreadnetworkdiagnosticsfeature.md)
- [enum MTRThreadNetworkDiagnosticsNetworkFault](./mtrthreadnetworkdiagnosticsnetworkfault.md)
- [enum MTRThreadNetworkDiagnosticsRoutingRole](./mtrthreadnetworkdiagnosticsroutingrole.md)
- [class MTRThreadNetworkDiagnosticsClusterNeighborTable](./mtrthreadnetworkdiagnosticsclusterneighbortable.md)
- [class MTRThreadNetworkDiagnosticsClusterNetworkFaultChangeEvent](./mtrthreadnetworkdiagnosticsclusternetworkfaultchangeevent.md)
- [class MTRThreadNetworkDiagnosticsClusterOperationalDatasetComponents](./mtrthreadnetworkdiagnosticsclusteroperationaldatasetcomponents.md)
- [class MTRThreadNetworkDiagnosticsClusterResetCountsParams](./mtrthreadnetworkdiagnosticsclusterresetcountsparams.md)
  The parameters of the Reset Counts command in the Thread Network Diagnostics cluster, which resets the cluster’s counts to zero.
- [class MTRThreadNetworkDiagnosticsClusterRouteTable](./mtrthreadnetworkdiagnosticsclusterroutetable.md)
- [class MTRThreadNetworkDiagnosticsClusterSecurityPolicy](./mtrthreadnetworkdiagnosticsclustersecuritypolicy.md)
### Interacting with the Color Control cluster
- [class MTRBaseClusterColorControl](./mtrbaseclustercolorcontrol.md)
  An interface for controlling the color properties of a device, such as a color-capable light.
- [struct MTRColorControlColorCapabilities](./mtrcolorcontrolcolorcapabilities.md)
- [enum MTRColorControlColorLoopAction](./mtrcolorcontrolcolorloopaction.md)
- [enum MTRColorControlColorLoopDirection](./mtrcolorcontrolcolorloopdirection.md)
- [struct MTRColorControlColorLoopUpdateFlags](./mtrcolorcontrolcolorloopupdateflags.md)
- [enum MTRColorControlColorMode](./mtrcolorcontrolcolormode.md)
- [struct MTRColorControlFeature](./mtrcolorcontrolfeature.md)
- [enum MTRColorControlHueDirection](./mtrcolorcontrolhuedirection.md)
- [enum MTRColorControlHueMoveMode](./mtrcolorcontrolhuemovemode.md)
- [enum MTRColorControlHueStepMode](./mtrcolorcontrolhuestepmode.md)
- [enum MTRColorControlSaturationMoveMode](./mtrcolorcontrolsaturationmovemode.md)
- [enum MTRColorControlSaturationStepMode](./mtrcolorcontrolsaturationstepmode.md)
- [class MTRColorControlClusterColorLoopSetParams](./mtrcolorcontrolclustercolorloopsetparams.md)
  The parameters of the Color Loop Set command in the Color Control cluster, which activates a color loop that cycles a light through its hues.
- [class MTRColorControlClusterEnhancedMoveHueParams](./mtrcolorcontrolclusterenhancedmovehueparams.md)
  The parameters of the Enhanced Move Hue command in the Color Control cluster, which starts a continuous transition from a light’s current hue.
- [class MTRColorControlClusterEnhancedMoveToHueAndSaturationParams](./mtrcolorcontrolclusterenhancedmovetohueandsaturationparams.md)
  The parameters of the Enhanced Move To Hue And Saturation command in the Color Control cluster, which moves a light to a hue and saturation.
- [class MTRColorControlClusterEnhancedMoveToHueParams](./mtrcolorcontrolclusterenhancedmovetohueparams.md)
  The parameters of the Enhanced Move To Hue command in the Color Control cluster, which moves a light smoothly to a target hue.
- [class MTRColorControlClusterEnhancedStepHueParams](./mtrcolorcontrolclusterenhancedstephueparams.md)
  The parameters of the Enhanced Step Hue command in the Color Control cluster, which moves a device’s hue in a stepped transition.
- [class MTRColorControlClusterMoveColorParams](./mtrcolorcontrolclustermovecolorparams.md)
  The parameters of the Move Color command in the Color Control cluster, which changes a device’s color at a requested rate.
- [class MTRColorControlClusterMoveColorTemperatureParams](./mtrcolorcontrolclustermovecolortemperatureparams.md)
  The parameters of the Move Color Temperature command in the Color Control cluster, which moves a light’s color temperature at a set rate.
- [class MTRColorControlClusterMoveHueParams](./mtrcolorcontrolclustermovehueparams.md)
  The parameters of the Move Hue command in the Color Control cluster, which changes a device’s hue at a requested rate.
- [class MTRColorControlClusterMoveSaturationParams](./mtrcolorcontrolclustermovesaturationparams.md)
  The parameters of the Move Saturation command in the Color Control cluster, which changes a device’s saturation at a requested rate.
- [class MTRColorControlClusterMoveToColorParams](./mtrcolorcontrolclustermovetocolorparams.md)
  The parameters of the Move To Color command in the Color Control cluster, which changes the color of a device to a target value over a transition time.
- [class MTRColorControlClusterMoveToColorTemperatureParams](./mtrcolorcontrolclustermovetocolortemperatureparams.md)
  The parameters of the Move To Color Temperature command in the Color Control cluster, which moves a device to a requested color temperature.
- [class MTRColorControlClusterMoveToHueAndSaturationParams](./mtrcolorcontrolclustermovetohueandsaturationparams.md)
  The parameters of the Move To Hue And Saturation command in the Color Control cluster, which moves a device to a requested hue and saturation.
- [class MTRColorControlClusterMoveToHueParams](./mtrcolorcontrolclustermovetohueparams.md)
  The parameters of the Move To Hue command in the Color Control cluster, which changes the hue of a device to a target value over a transition time.
- [class MTRColorControlClusterMoveToSaturationParams](./mtrcolorcontrolclustermovetosaturationparams.md)
  The parameters of the Move To Saturation command in the Color Control cluster, which moves a device to a requested saturation.
- [class MTRColorControlClusterStepColorParams](./mtrcolorcontrolclusterstepcolorparams.md)
  The parameters of the Step Color command in the Color Control cluster, which changes the color of a device by a relative step over a transition time.
- [class MTRColorControlClusterStepColorTemperatureParams](./mtrcolorcontrolclusterstepcolortemperatureparams.md)
  The parameters of the Step Color Temperature command in the Color Control cluster, which steps a light’s color temperature by a step size.
- [class MTRColorControlClusterStepHueParams](./mtrcolorcontrolclusterstephueparams.md)
  The parameters of the Step Hue command in the Color Control cluster, which changes the hue of a device by a relative step over a transition time.
- [class MTRColorControlClusterStepSaturationParams](./mtrcolorcontrolclusterstepsaturationparams.md)
  The parameters of the Step Saturation command in the Color Control cluster, which changes the saturation of a device by a relative step over a transition time.
- [class MTRColorControlClusterStopMoveStepParams](./mtrcolorcontrolclusterstopmovestepparams.md)
  The parameters of the Stop Move Step command in the Color Control cluster, which stops move and step transitions in progress.
### Interacting with the Operational Credentials cluster
- [class MTROperationalCredentialsClusterAddNOCParams](./mtroperationalcredentialsclusteraddnocparams.md)
  The parameters of the Add NOC command in the Operational Credentials cluster, which adds a new node operational certificate to a device.
- [class MTROperationalCredentialsClusterAddTrustedRootCertificateParams](./mtroperationalcredentialsclusteraddtrustedrootcertificateparams.md)
  The parameters of the Add Trusted Root Certificate command in the Operational Credentials cluster, which adds a trusted root certificate.
- [class MTROperationalCredentialsClusterAttestationRequestParams](./mtroperationalcredentialsclusterattestationrequestparams.md)
  The parameters of the Attestation Request command in the Operational Credentials cluster, which requests attestation information.
- [class MTROperationalCredentialsClusterAttestationResponseParams](./mtroperationalcredentialsclusterattestationresponseparams.md)
  The response that the Attestation Request command in the Operational Credentials cluster returns, with attestation elements and a signature.
- [class MTROperationalCredentialsClusterCSRRequestParams](./mtroperationalcredentialsclustercsrrequestparams.md)
  The parameters of the CSR Request command in the Operational Credentials cluster, which requests a certificate signing request.
- [class MTROperationalCredentialsClusterCSRResponseParams](./mtroperationalcredentialsclustercsrresponseparams.md)
  The response that the CSR Request command in the Operational Credentials cluster returns, with a certificate signing request and a signature.
- [class MTROperationalCredentialsClusterCertificateChainRequestParams](./mtroperationalcredentialsclustercertificatechainrequestparams.md)
  The parameters of the Certificate Chain Request command in the Operational Credentials cluster, which requests an attestation certificate.
- [class MTROperationalCredentialsClusterCertificateChainResponseParams](./mtroperationalcredentialsclustercertificatechainresponseparams.md)
  The response that the Certificate Chain Request command in the Operational Credentials cluster returns, with the requested certificate.
- [class MTROperationalCredentialsClusterFabricDescriptorStruct](./mtroperationalcredentialsclusterfabricdescriptorstruct.md)
- [class MTROperationalCredentialsClusterNOCResponseParams](./mtroperationalcredentialsclusternocresponseparams.md)
  The response that commands such as Add NOC and Remove Fabric in the Operational Credentials cluster return, with a status code and fabric index.
- [class MTROperationalCredentialsClusterNOCStruct](./mtroperationalcredentialsclusternocstruct.md)
- [class MTROperationalCredentialsClusterRemoveFabricParams](./mtroperationalcredentialsclusterremovefabricparams.md)
  The parameters of the Remove Fabric command in the Operational Credentials cluster, which removes a fabric and all its fabric-scoped data.
- [class MTROperationalCredentialsClusterUpdateFabricLabelParams](./mtroperationalcredentialsclusterupdatefabriclabelparams.md)
  The parameters of the Update Fabric Label command in the Operational Credentials cluster, which sets the user-visible label of a fabric.
- [class MTROperationalCredentialsClusterUpdateNOCParams](./mtroperationalcredentialsclusterupdatenocparams.md)
  The parameters of the Update NOC command in the Operational Credentials cluster, which updates the node operational certificates of a device.
- [class MTROperationalCredentialsClusterFabricDescriptor](./mtroperationalcredentialsclusterfabricdescriptor.md)
### Interacting with the Actions cluster
- [class MTRBaseClusterActions](./mtrbaseclusteractions.md)
  An interface that exposes logical groupings of endpoints and their associated actions.
- [class MTRActionsClusterActionFailedEvent](./mtractionsclusteractionfailedevent.md)
- [class MTRActionsClusterActionStruct](./mtractionsclusteractionstruct.md)
- [class MTRActionsClusterDisableActionParams](./mtractionsclusterdisableactionparams.md)
  The parameters of the Disable Action command in the Actions cluster, which disables an action.
- [class MTRActionsClusterDisableActionWithDurationParams](./mtractionsclusterdisableactionwithdurationparams.md)
  The parameters of the Disable Action With Duration command in the Actions cluster, which disables an action for a duration.
- [class MTRActionsClusterEnableActionParams](./mtractionsclusterenableactionparams.md)
  The parameters of the Enable Action command in the Actions cluster, which enables an action.
- [class MTRActionsClusterEnableActionWithDurationParams](./mtractionsclusterenableactionwithdurationparams.md)
  The parameters of the Enable Action With Duration command in the Actions cluster, which enables an action for a duration.
- [class MTRActionsClusterEndpointListStruct](./mtractionsclusterendpointliststruct.md)
- [class MTRActionsClusterInstantActionParams](./mtractionsclusterinstantactionparams.md)
  The parameters of the Instant Action command in the Actions cluster, which triggers an instantaneous action.
- [class MTRActionsClusterInstantActionWithTransitionParams](./mtractionsclusterinstantactionwithtransitionparams.md)
  The parameters of the Instant Action With Transition command in the Actions cluster, which triggers an action with a transition time.
- [class MTRActionsClusterPauseActionParams](./mtractionsclusterpauseactionparams.md)
  The parameters of the Pause Action command in the Actions cluster, which pauses an action.
- [class MTRActionsClusterPauseActionWithDurationParams](./mtractionsclusterpauseactionwithdurationparams.md)
  The parameters of the Pause Action With Duration command in the Actions cluster, which pauses an action for a duration.
- [class MTRActionsClusterResumeActionParams](./mtractionsclusterresumeactionparams.md)
  The parameters of the Resume Action command in the Actions cluster, which resumes an action.
- [class MTRActionsClusterStartActionParams](./mtractionsclusterstartactionparams.md)
  The parameters of the Start Action command in the Actions cluster, which starts an action.
- [class MTRActionsClusterStartActionWithDurationParams](./mtractionsclusterstartactionwithdurationparams.md)
  The parameters of the Start Action With Duration command in the Actions cluster, which starts an action for a duration.
- [class MTRActionsClusterStateChangedEvent](./mtractionsclusterstatechangedevent.md)
- [class MTRActionsClusterStopActionParams](./mtractionsclusterstopactionparams.md)
  The parameters of the Stop Action command in the Actions cluster, which stops an action.
- [enum MTRActionsActionError](./mtractionsactionerror.md)
- [enum MTRActionsActionState](./mtractionsactionstate.md)
- [enum MTRActionsActionType](./mtractionsactiontype.md)
- [struct MTRActionsCommandBits](./mtractionscommandbits.md)
- [enum MTRActionsEndpointListType](./mtractionsendpointlisttype.md)
### Interacting with the Software Diagnostics cluster
- [struct MTRThermostatFeature](./mtrthermostatfeature.md)
- [struct MTRSoftwareDiagnosticsFeature](./mtrsoftwarediagnosticsfeature.md)
- [class MTRBaseClusterSoftwareDiagnostics](./mtrbaseclustersoftwarediagnostics.md)
  An interface to the software diagnostic metrics that a node provides for diagnosing problems.
- [class MTRSoftwareDiagnosticsClusterResetWatermarksParams](./mtrsoftwarediagnosticsclusterresetwatermarksparams.md)
  The parameters of the Reset Watermarks command in the Software Diagnostics cluster, which resets the heap and stack high watermarks.
- [class MTRSoftwareDiagnosticsClusterSoftwareFaultEvent](./mtrsoftwarediagnosticsclustersoftwarefaultevent.md)
- [class MTRSoftwareDiagnosticsClusterThreadMetricsStruct](./mtrsoftwarediagnosticsclusterthreadmetricsstruct.md)
- [class MTRSoftwareDiagnosticsClusterThreadMetrics](./mtrsoftwarediagnosticsclusterthreadmetrics.md)
### Interacting with the Time Synchronization cluster
- [enum MTRTimeFormatLocalizationCalendarType](./mtrtimeformatlocalizationcalendartype.md)
- [enum MTRTimeFormatLocalizationHourFormat](./mtrtimeformatlocalizationhourformat.md)
- [enum MTRTimeSynchronizationGranularity](./mtrtimesynchronizationgranularity.md)
- [enum MTRTimeSynchronizationTimeSource](./mtrtimesynchronizationtimesource.md)
- [class MTRTimeSynchronizationClusterDSTOffsetStruct](./mtrtimesynchronizationclusterdstoffsetstruct.md)
- [class MTRTimeSynchronizationClusterTimeZoneStruct](./mtrtimesynchronizationclustertimezonestruct.md)
- [class MTRTimeSynchronizationClusterDstOffsetType](./mtrtimesynchronizationclusterdstoffsettype.md)
- [class MTRTimeSynchronizationClusterTimeZoneType](./mtrtimesynchronizationclustertimezonetype.md)
### Interacting with the OTA Software Update Provider cluster
- [class MTRBaseClusterOTASoftwareUpdateProvider](./mtrbaseclusterotasoftwareupdateprovider-8bnit.md)
  An interface for reading the attributes of, and sending commands to, a node that acts as an over-the-air (OTA) software update provider.
- [class MTROTAHeader](./mtrotaheader.md)
- [class MTROTASoftwareUpdateProviderClusterApplyUpdateRequestParams](./mtrotasoftwareupdateproviderclusterapplyupdaterequestparams-1mlcr.md)
  The parameters of the Apply Update Request command in the OTA Software Update Provider cluster, which asks how to handle a downloaded image.
- [class MTROTASoftwareUpdateProviderClusterApplyUpdateResponseParams](./mtrotasoftwareupdateproviderclusterapplyupdateresponseparams-36zc9.md)
  The response that the Apply Update Request command in the OTA Software Update Provider cluster returns, with an action and a delay time.
- [class MTROTASoftwareUpdateProviderClusterNotifyUpdateAppliedParams](./mtrotasoftwareupdateproviderclusternotifyupdateappliedparams-5eau8.md)
  The parameters of the Notify Update Applied command in the OTA Software Update Provider cluster, which reports that a node applied an update.
- [class MTROTASoftwareUpdateProviderClusterQueryImageParams](./mtrotasoftwareupdateproviderclusterqueryimageparams-8z02b.md)
  The parameters of the Query Image command in the OTA Software Update Provider cluster, which checks whether a new software image is available.
- [class MTROTASoftwareUpdateProviderClusterQueryImageResponseParams](./mtrotasoftwareupdateproviderclusterqueryimageresponseparams-6wuvt.md)
  The response that the Query Image command in the OTA Software Update Provider cluster returns, with an update status and image details.
- [class MTROTASoftwareUpdateRequestorClusterAnnounceOTAProviderParams](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-8dobu.md)
  The parameters of the Announce OTA Provider command in the OTA Software Update Requestor cluster, which announces the presence of an OTA Provider.
- [class MTROTASoftwareUpdateRequestorClusterDownloadErrorEvent](./mtrotasoftwareupdaterequestorclusterdownloaderrorevent-2w5rw.md)
- [class MTROTASoftwareUpdateRequestorClusterProviderLocation](./mtrotasoftwareupdaterequestorclusterproviderlocation-76vsq.md)
- [class MTROTASoftwareUpdateRequestorClusterStateTransitionEvent](./mtrotasoftwareupdaterequestorclusterstatetransitionevent-3xhxb.md)
- [class MTROTASoftwareUpdateRequestorClusterVersionAppliedEvent](./mtrotasoftwareupdaterequestorclusterversionappliedevent-94prr.md)
- [enum MTROTAImageDigestType](./mtrotaimagedigesttype.md)
- [enum MTROTASoftwareUpdateProviderOTAApplyUpdateAction](./mtrotasoftwareupdateproviderotaapplyupdateaction-klmu.md)
- [enum MTROTASoftwareUpdateProviderOTADownloadProtocol](./mtrotasoftwareupdateproviderotadownloadprotocol-1ixcq.md)
- [enum MTROTASoftwareUpdateProviderOTAQueryStatus](./mtrotasoftwareupdateproviderotaquerystatus-31lx3.md)
- [enum MTROTASoftwareUpdateRequestorOTAAnnouncementReason](./mtrotasoftwareupdaterequestorotaannouncementreason-30elp.md)
- [enum MTROTASoftwareUpdateRequestorOTAChangeReason](./mtrotasoftwareupdaterequestorotachangereason-6355y.md)
- [enum MTROTASoftwareUpdateRequestorOTAUpdateState](./mtrotasoftwareupdaterequestorotaupdatestate-3tft6.md)
- [class MTROtaSoftwareUpdateRequestorClusterStateTransitionEvent](./mtrotasoftwareupdaterequestorclusterstatetransitionevent-1xzd5.md)
- [class MTROtaSoftwareUpdateRequestorClusterVersionAppliedEvent](./mtrotasoftwareupdaterequestorclusterversionappliedevent-970fn.md)
- [class MTROtaSoftwareUpdateRequestorClusterAnnounceOtaProviderParams](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-1ucwe.md)
  The parameters of the Announce OTA Provider command in the OTA Software Update Requestor cluster, which announces the presence of an OTA Provider.
- [class MTROtaSoftwareUpdateRequestorClusterDownloadErrorEvent](./mtrotasoftwareupdaterequestorclusterdownloaderrorevent-73h3t.md)
- [class MTROtaSoftwareUpdateRequestorClusterProviderLocation](./mtrotasoftwareupdaterequestorclusterproviderlocation-yhnm.md)
- [enum MTROtaSoftwareUpdateRequestorOTAAnnouncementReason](./mtrotasoftwareupdaterequestorotaannouncementreason-86f8n.md)
- [enum MTROtaSoftwareUpdateRequestorOTAChangeReason](./mtrotasoftwareupdaterequestorotachangereason-4ixti.md)
- [enum MTROtaSoftwareUpdateRequestorOTAUpdateState](./mtrotasoftwareupdaterequestorotaupdatestate-18cur.md)
### Interacting with the OTA Software Update Requestor cluster
- [class MTRBaseClusterOTASoftwareUpdateRequestor](./mtrbaseclusterotasoftwareupdaterequestor-9n6nb.md)
  An interface for reading the attributes of, and sending commands to, a node that acts as an over-the-air (OTA) software update requestor.
- [class MTROtaSoftwareUpdateProviderClusterApplyUpdateRequestParams](./mtrotasoftwareupdateproviderclusterapplyupdaterequestparams-5k4nj.md)
  The parameters of the Apply Update Request command in the OTA Software Update Provider cluster, which asks how to handle a downloaded image.
- [class MTROtaSoftwareUpdateProviderClusterApplyUpdateResponseParams](./mtrotasoftwareupdateproviderclusterapplyupdateresponseparams-92als.md)
  The response that the Apply Update Request command in the OTA Software Update Provider cluster returns, with an action and a delay time.
- [class MTROtaSoftwareUpdateProviderClusterNotifyUpdateAppliedParams](./mtrotasoftwareupdateproviderclusternotifyupdateappliedparams-6s1jv.md)
  The parameters of the Notify Update Applied command in the OTA Software Update Provider cluster, which reports that a node applied an update.
- [class MTROtaSoftwareUpdateProviderClusterQueryImageParams](./mtrotasoftwareupdateproviderclusterqueryimageparams-zidv.md)
- [class MTROtaSoftwareUpdateProviderClusterQueryImageResponseParams](./mtrotasoftwareupdateproviderclusterqueryimageresponseparams-48oao.md)
  The response that the Query Image command in the OTA Software Update Provider cluster returns, with an update status and image details.
- [enum MTROtaSoftwareUpdateProviderOTAApplyUpdateAction](./mtrotasoftwareupdateproviderotaapplyupdateaction-7hisl.md)
- [enum MTROtaSoftwareUpdateProviderOTADownloadProtocol](./mtrotasoftwareupdateproviderotadownloadprotocol-c5qi.md)
- [enum MTROtaSoftwareUpdateProviderOTAQueryStatus](./mtrotasoftwareupdateproviderotaquerystatus-4w7ot.md)
### Interacting with the Unit Testing cluster
- [struct MTRUnitTestingBitmap16MaskMap](./mtrunittestingbitmap16maskmap.md)
- [struct MTRUnitTestingBitmap32MaskMap](./mtrunittestingbitmap32maskmap.md)
- [struct MTRUnitTestingBitmap64MaskMap](./mtrunittestingbitmap64maskmap.md)
- [struct MTRUnitTestingBitmap8MaskMap](./mtrunittestingbitmap8maskmap.md)
- [enum MTRUnitTestingSimple](./mtrunittestingsimple.md)
- [struct MTRUnitTestingSimpleBitmap](./mtrunittestingsimplebitmap.md)
- [class MTRUnitTestingClusterTestFabricScoped](./mtrunittestingclustertestfabricscoped.md)
- [class MTRUnitTestingClusterTestFabricScopedEventEvent](./mtrunittestingclustertestfabricscopedeventevent.md)
- [class MTRUnitTestingClusterTestListInt8UArgumentRequestParams](./mtrunittestingclustertestlistint8uargumentrequestparams.md)
  The parameters of the Test List Int8U Argument Request command in the Unit Testing cluster, which sends a list of 8-bit unsigned integers.
- [class MTRUnitTestingClusterTestListInt8UReverseRequestParams](./mtrunittestingclustertestlistint8ureverserequestparams.md)
  The parameters of the Test List Int8U Reverse Request command in the Unit Testing cluster, which sends a list of integers to reverse.
- [class MTRUnitTestingClusterTestListInt8UReverseResponseParams](./mtrunittestingclustertestlistint8ureverseresponseparams.md)
  The response that the Test List Int8U Reverse Request command in the Unit Testing cluster returns, which carries the reversed list.
- [class MTRUnitTestingClusterTestListNestedStructListArgumentRequestParams](./mtrunittestingclustertestlistnestedstructlistargumentrequestparams.md)
  The parameters of the Test List Nested Struct List Argument Request command in the Unit Testing cluster, which sends nested structures.
- [class MTRUnitTestingClusterTestListStructArgumentRequestParams](./mtrunittestingclustertestliststructargumentrequestparams.md)
  The parameters of the Test List Struct Argument Request command in the Unit Testing cluster, which sends a list of simple structures.
- [class MTRUnitTestingClusterTestListStructOctet](./mtrunittestingclustertestliststructoctet.md)
- [class MTRUnitTestingClusterTestNestedStructArgumentRequestParams](./mtrunittestingclustertestnestedstructargumentrequestparams.md)
  The parameters of the Test Nested Struct Argument Request command in the Unit Testing cluster, which sends a nested structure.
- [class MTRUnitTestingClusterTestNestedStructListArgumentRequestParams](./mtrunittestingclustertestnestedstructlistargumentrequestparams.md)
  The parameters of the Test Nested Struct List Argument Request command in the Unit Testing cluster, which sends a nested structure list.
- [class MTRUnitTestingClusterTestNotHandledParams](./mtrunittestingclustertestnothandledparams.md)
  The parameters of the Test Not Handled command in the Unit Testing cluster, a command without arguments that the server doesn’t handle.
- [class MTRUnitTestingClusterTestNullableOptionalRequestParams](./mtrunittestingclustertestnullableoptionalrequestparams.md)
  The parameters of the Test Nullable Optional Request command in the Unit Testing cluster, which sends a nullable, optional argument.
- [class MTRUnitTestingClusterTestNullableOptionalResponseParams](./mtrunittestingclustertestnullableoptionalresponseparams.md)
  The response that the Test Nullable Optional Request command in the Unit Testing cluster returns, describing the argument it received.
- [class MTRUnitTestingClusterTestParams](./mtrunittestingclustertestparams.md)
  The parameters of the Test command in the Unit Testing cluster, which resets attribute storage to its default values.
- [class MTRUnitTestingClusterTestSimpleArgumentRequestParams](./mtrunittestingclustertestsimpleargumentrequestparams.md)
  The parameters of the Test Simple Argument Request command in the Unit Testing cluster, which sends a Boolean argument.
- [class MTRUnitTestingClusterTestSimpleArgumentResponseParams](./mtrunittestingclustertestsimpleargumentresponseparams.md)
  The response that the Test Simple Argument Request command in the Unit Testing cluster returns, which carries a Boolean value.
- [class MTRUnitTestingClusterTestSimpleOptionalArgumentRequestParams](./mtrunittestingclustertestsimpleoptionalargumentrequestparams.md)
  The parameters of the Test Simple Optional Argument Request command in the Unit Testing cluster, which sends an optional Boolean argument.
- [class MTRUnitTestingClusterTestSpecificParams](./mtrunittestingclustertestspecificparams.md)
  The parameters of the Test Specific command in the Unit Testing cluster, a command without arguments that has a specific response.
- [class MTRUnitTestingClusterTestSpecificResponseParams](./mtrunittestingclustertestspecificresponseparams.md)
  The response that the Test Specific command in the Unit Testing cluster returns, which carries a single integer value.
- [class MTRUnitTestingClusterTestStructArgumentRequestParams](./mtrunittestingclusterteststructargumentrequestparams.md)
  The parameters of the Test Struct Argument Request command in the Unit Testing cluster, which sends a simple structure.
- [class MTRUnitTestingClusterTestStructArrayArgumentRequestParams](./mtrunittestingclusterteststructarrayargumentrequestparams.md)
  The parameters of the Test Struct Array Argument Request command in the Unit Testing cluster, which sends lists that include structures.
- [class MTRUnitTestingClusterTestStructArrayArgumentResponseParams](./mtrunittestingclusterteststructarrayargumentresponseparams.md)
  The response that the Test Struct Array Argument Request command in the Unit Testing cluster returns, with list and scalar values.
- [class MTRUnitTestingClusterTestUnknownCommandParams](./mtrunittestingclustertestunknowncommandparams.md)
  The parameters of the Test Unknown Command command in the Unit Testing cluster, a command that servers don’t implement.
- [class MTRUnitTestingClusterTimedInvokeRequestParams](./mtrunittestingclustertimedinvokerequestparams.md)
  The parameters of the Timed Invoke Request command in the Unit Testing cluster, which succeeds when the invocation meets the timed-invoke requirements.
- [class MTRUserLabelClusterLabelStruct](./mtruserlabelclusterlabelstruct.md)
- [class MTRTimeSynchronizationClusterSetUtcTimeParams](./mtrtimesynchronizationclustersetutctimeparams-2ms2i.md)
  The parameters of the Set UTC Time command in the Time Synchronization cluster, which sets the node’s Coordinated Universal Time (UTC).
- [class MTRUnitTestingClusterBooleanResponseParams](./mtrunittestingclusterbooleanresponseparams.md)
  The response that several structure and list argument commands in the Unit Testing cluster return, which carries a single Boolean value.
- [class MTRUnitTestingClusterDoubleNestedStructList](./mtrunittestingclusterdoublenestedstructlist.md)
- [class MTRUnitTestingClusterNestedStruct](./mtrunittestingclusternestedstruct.md)
- [class MTRUnitTestingClusterNestedStructList](./mtrunittestingclusternestedstructlist.md)
- [class MTRUnitTestingClusterNullablesAndOptionalsStruct](./mtrunittestingclusternullablesandoptionalsstruct.md)
- [class MTRUnitTestingClusterSimpleStruct](./mtrunittestingclustersimplestruct.md)
- [class MTRUnitTestingClusterSimpleStructEchoRequestParams](./mtrunittestingclustersimplestructechorequestparams.md)
  The parameters of the Simple Struct Echo Request command in the Unit Testing cluster, which sends a structure for the server to echo.
- [class MTRUnitTestingClusterSimpleStructResponseParams](./mtrunittestingclustersimplestructresponseparams.md)
  The response that the Simple Struct Echo Request command in the Unit Testing cluster returns, which carries a simple structure.
- [class MTRUnitTestingClusterTestAddArgumentsParams](./mtrunittestingclustertestaddargumentsparams.md)
  The parameters of the Test Add Arguments command in the Unit Testing cluster, which sends two integers for the server to add.
- [class MTRUnitTestingClusterTestAddArgumentsResponseParams](./mtrunittestingclustertestaddargumentsresponseparams.md)
  The response that the Test Add Arguments command in the Unit Testing cluster returns, which carries the sum of the two arguments.
- [class MTRUnitTestingClusterTestComplexNullableOptionalRequestParams](./mtrunittestingclustertestcomplexnullableoptionalrequestparams.md)
  The parameters of the Test Complex Nullable Optional Request command in the Unit Testing cluster, which sends nullable and optional values.
- [class MTRUnitTestingClusterTestComplexNullableOptionalResponseParams](./mtrunittestingclustertestcomplexnullableoptionalresponseparams.md)
  The response that the Test Complex Nullable Optional Request command in the Unit Testing cluster returns, describing what it received.
- [class MTRUnitTestingClusterTestEmitTestEventRequestParams](./mtrunittestingclustertestemittesteventrequestparams.md)
  The parameters of the Test Emit Test Event Request command in the Unit Testing cluster, which logs a Test Event with the given values.
- [class MTRUnitTestingClusterTestEmitTestEventResponseParams](./mtrunittestingclustertestemittesteventresponseparams.md)
  The response that the Test Emit Test Event Request command in the Unit Testing cluster returns, which carries the logged event’s ID.
- [class MTRUnitTestingClusterTestEmitTestFabricScopedEventRequestParams](./mtrunittestingclustertestemittestfabricscopedeventrequestparams.md)
  The parameters of the Test Emit Test Fabric Scoped Event Request command in the Unit Testing cluster, which logs a fabric-scoped test event.
- [class MTRUnitTestingClusterTestEmitTestFabricScopedEventResponseParams](./mtrunittestingclustertestemittestfabricscopedeventresponseparams.md)
  The response that the Test Emit Test Fabric Scoped Event Request command in the Unit Testing cluster returns, with the logged event’s ID.
- [class MTRUnitTestingClusterTestEnumsRequestParams](./mtrunittestingclustertestenumsrequestparams.md)
  The parameters of the Test Enums Request command in the Unit Testing cluster, which sends a vendor ID and an enumeration value to echo.
- [class MTRUnitTestingClusterTestEnumsResponseParams](./mtrunittestingclustertestenumsresponseparams.md)
  The response that the Test Enums Request command in the Unit Testing cluster returns, which echoes the vendor ID and enumeration value.
- [class MTRUnitTestingClusterTestEventEvent](./mtrunittestingclustertesteventevent.md)
- [class MTRTestClusterClusterBooleanResponseParams](./mtrtestclusterclusterbooleanresponseparams.md)
  The response that several argument test commands in the Unit Testing cluster return, with a single Boolean value.
- [class MTRTestClusterClusterDoubleNestedStructList](./mtrtestclusterclusterdoublenestedstructlist.md)
- [class MTRTestClusterClusterNestedStruct](./mtrtestclusterclusternestedstruct.md)
- [class MTRTestClusterClusterNestedStructList](./mtrtestclusterclusternestedstructlist.md)
- [class MTRTestClusterClusterNullablesAndOptionalsStruct](./mtrtestclusterclusternullablesandoptionalsstruct.md)
- [class MTRTestClusterClusterSimpleStruct](./mtrtestclusterclustersimplestruct.md)
- [class MTRTestClusterClusterSimpleStructEchoRequestParams](./mtrtestclusterclustersimplestructechorequestparams.md)
  The parameters of the Simple Struct Echo Request command in the Unit Testing cluster, which echoes a structure back.
- [class MTRTestClusterClusterSimpleStructResponseParams](./mtrtestclusterclustersimplestructresponseparams.md)
  The response that the Simple Struct Echo Request command in the Unit Testing cluster returns, with a single structure.
- [class MTRTestClusterClusterTestAddArgumentsParams](./mtrtestclusterclustertestaddargumentsparams.md)
  The parameters of the Test Add Arguments command in the Unit Testing cluster, which returns the sum of two arguments.
- [class MTRTestClusterClusterTestAddArgumentsResponseParams](./mtrtestclusterclustertestaddargumentsresponseparams.md)
  The response that the Test Add Arguments command in the Unit Testing cluster returns, with the sum of its two arguments.
- [class MTRTestClusterClusterTestComplexNullableOptionalRequestParams](./mtrtestclusterclustertestcomplexnullableoptionalrequestparams.md)
  The parameters of the Test Complex Nullable Optional Request command in the Unit Testing cluster, with nullable and optional arguments.
- [class MTRTestClusterClusterTestComplexNullableOptionalResponseParams](./mtrtestclusterclustertestcomplexnullableoptionalresponseparams.md)
  The response that the Test Complex Nullable Optional Request command in the Unit Testing cluster returns, about the arguments it received.
- [class MTRTestClusterClusterTestEmitTestEventRequestParams](./mtrtestclusterclustertestemittesteventrequestparams.md)
  The parameters of the Test Emit Test Event Request command in the Unit Testing cluster, which logs a test event.
- [class MTRTestClusterClusterTestEmitTestEventResponseParams](./mtrtestclusterclustertestemittesteventresponseparams.md)
  The response that the Test Emit Test Event Request command in the Unit Testing cluster returns, with the event ID.
- [class MTRTestClusterClusterTestEmitTestFabricScopedEventRequestParams](./mtrtestclusterclustertestemittestfabricscopedeventrequestparams.md)
  The parameters of the Test Emit Test Fabric Scoped Event Request command in the Unit Testing cluster, which logs a test event.
- [class MTRTestClusterClusterTestEmitTestFabricScopedEventResponseParams](./mtrtestclusterclustertestemittestfabricscopedeventresponseparams.md)
  The response that the Test Emit Test Fabric Scoped Event Request command in the Unit Testing cluster returns, with the event ID.
- [struct MTRTestClusterBitmap16MaskMap](./mtrtestclusterbitmap16maskmap.md)
- [struct MTRTestClusterBitmap32MaskMap](./mtrtestclusterbitmap32maskmap.md)
- [struct MTRTestClusterBitmap64MaskMap](./mtrtestclusterbitmap64maskmap.md)
- [struct MTRTestClusterBitmap8MaskMap](./mtrtestclusterbitmap8maskmap.md)
- [struct MTRTestClusterSimpleBitmap](./mtrtestclustersimplebitmap.md)
### Interacting with the Media Playback cluster
- [class MTRMediaPlaybackClusterFastForwardParams](./mtrmediaplaybackclusterfastforwardparams.md)
  The parameters of the Fast Forward command in the Media Playback cluster, which advances through media.
- [class MTRMediaPlaybackClusterNextParams](./mtrmediaplaybackclusternextparams.md)
  The parameters of the Next command in the Media Playback cluster, which typically moves to the next media item.
- [class MTRMediaPlaybackClusterPauseParams](./mtrmediaplaybackclusterpauseparams.md)
  The parameters of the Pause command in the Media Playback cluster, which pauses media.
- [class MTRMediaPlaybackClusterPlayParams](./mtrmediaplaybackclusterplayparams.md)
  The parameters of the Play command in the Media Playback cluster, which plays media.
- [class MTRMediaPlaybackClusterPlaybackPositionStruct](./mtrmediaplaybackclusterplaybackpositionstruct.md)
- [class MTRMediaPlaybackClusterPlaybackResponseParams](./mtrmediaplaybackclusterplaybackresponseparams.md)
  The response that the playback commands in the Media Playback cluster return, which carries a status and optional data.
- [class MTRMediaPlaybackClusterPreviousParams](./mtrmediaplaybackclusterpreviousparams.md)
  The parameters of the Previous command in the Media Playback cluster, which typically moves to the previous media item.
- [class MTRMediaPlaybackClusterRewindParams](./mtrmediaplaybackclusterrewindparams.md)
  The parameters of the Rewind command in the Media Playback cluster, which rewinds through media.
- [class MTRMediaPlaybackClusterSeekParams](./mtrmediaplaybackclusterseekparams.md)
  The parameters of the Seek command in the Media Playback cluster, which moves playback to a target position in the media.
- [class MTRMediaPlaybackClusterSkipBackwardParams](./mtrmediaplaybackclusterskipbackwardparams.md)
  The parameters of the Skip Backward command in the Media Playback cluster, which skips backward in the media by a set amount of time.
- [class MTRMediaPlaybackClusterSkipForwardParams](./mtrmediaplaybackclusterskipforwardparams.md)
  The parameters of the Skip Forward command in the Media Playback cluster, which skips forward in the media by a set amount of time.
- [class MTRMediaPlaybackClusterStartOverParams](./mtrmediaplaybackclusterstartoverparams.md)
  The parameters of the Start Over command in the Media Playback cluster, which starts the current media item over.
- [class MTRMediaPlaybackClusterStopParams](./mtrmediaplaybackclusterstopparams.md)
  The parameters of the Stop command in the Media Playback cluster, which stops media.
### Interacting with other clusters
- [struct MTRPressureMeasurementFeature](./mtrpressuremeasurementfeature.md)
- [class MTRBasicInformationClusterProductAppearanceStruct](./mtrbasicinformationclusterproductappearancestruct.md)
- [class MTRBridgedDeviceBasicInformationClusterProductAppearanceStruct](./mtrbridgeddevicebasicinformationclusterproductappearancestruct.md)
- [class MTRBaseClusterAccessControl](./mtrbaseclusteraccesscontrol.md)
  An interface to a node’s access control list, which governs access to its endpoints and clusters.
- [class MTRBaseClusterAccountLogin](./mtrbaseclusteraccountlogin.md)
  An interface for aligning the user account on a content app with the user account on a client.
- [class MTRBaseClusterAdministratorCommissioning](./mtrbaseclusteradministratorcommissioning.md)
  An interface for triggering a node to allow a new administrator to commission it.
- [class MTRBaseClusterApplicationBasic](./mtrbaseclusterapplicationbasic.md)
  An interface to information about a content app running on a video player device.
- [class MTRBaseClusterAudioOutput](./mtrbaseclusteraudiooutput.md)
  An interface for controlling the output on a video player device such as a TV.
- [class MTRBaseClusterBallastConfiguration](./mtrbaseclusterballastconfiguration.md)
  An interface for configuring a lighting ballast.
- [class MTRBaseClusterBarrierControl](./mtrbaseclusterbarriercontrol.md)
  An interface for controlling a barrier, such as a garage door.
- [class MTRBaseClusterBasicInformation](./mtrbaseclusterbasicinformation.md)
  An interface to basic information about a node, such as its vendor ID, product ID, and serial number.
- [class MTRBaseClusterBinaryInputBasic](./mtrbaseclusterbinaryinputbasic.md)
  An interface for reading the value of a binary measurement and accessing various characteristics of that measurement.
- [class MTRBaseClusterBinding](./mtrbaseclusterbinding.md)
  An interface that replaces the Zigbee Device Object (ZDO) support for the binding table.
- [class MTRBaseClusterBooleanState](./mtrbaseclusterbooleanstate.md)
  An interface to a node’s Boolean state value.
- [class MTRBaseClusterBridgedDeviceBasic](./mtrbaseclusterbridgeddevicebasic.md)
  An interface to basic information about a device bridged from a non-Matter technology.
- [class MTRBaseClusterBridgedDeviceBasicInformation](./mtrbaseclusterbridgeddevicebasicinformation.md)
  An interface to basic information about a device bridged from a non-Matter technology.
- [class MTRBaseClusterChannel](./mtrbaseclusterchannel.md)
  An interface for controlling the current channel on a device.
- [class MTRBaseClusterDescriptor](./mtrbaseclusterdescriptor.md)
  An interface that replaces the Zigbee Device Object (ZDO) support for describing a node, its endpoints, and its clusters.
- [class MTRBaseClusterDiagnosticLogs](./mtrbaseclusterdiagnosticlogs.md)
  An interface for retrieving unstructured diagnostic logs from a node.
- [class MTRBaseClusterElectricalMeasurement](./mtrbaseclusterelectricalmeasurement.md)
  An interface to the attributes that describe the instantaneous electrical properties of a device.
- [class MTRBaseClusterEthernetNetworkDiagnostics](./mtrbaseclusterethernetnetworkdiagnostics.md)
  An interface to the Ethernet network diagnostic metrics that a node provides for diagnosing problems.
- [class MTRBaseClusterFanControl](./mtrbaseclusterfancontrol.md)
  An interface for controlling a fan in a heating and cooling system.
- [class MTRBaseClusterFixedLabel](./mtrbaseclusterfixedlabel.md)
  An interface that lets a device tag an endpoint with zero or more read-only labels.
- [class MTRBaseClusterFlowMeasurement](./mtrbaseclusterflowmeasurement.md)
  An interface for reading flow measurements.
- [class MTRBaseClusterGeneralCommissioning](./mtrbaseclustergeneralcommissioning.md)
  An interface for managing global aspects of the commissioning flow.
- [class MTRBaseClusterGeneralDiagnostics](./mtrbaseclustergeneraldiagnostics.md)
  An interface to the general diagnostic metrics that a node provides for diagnosing problems.
- [class MTRBaseClusterGroupKeyManagement](./mtrbaseclustergroupkeymanagement.md)
  An interface for managing group keys.
- [class MTRBaseClusterGroups](./mtrbaseclustergroups.md)
  An interface for configuring and manipulating groups.
- [class MTRBaseClusterIdentify](./mtrbaseclusteridentify.md)
  An interface for putting a device into identification mode, such as by flashing a light.
- [class MTRBaseClusterIlluminanceMeasurement](./mtrbaseclusterilluminancemeasurement.md)
  An interface for reading illuminance measurements.
- [class MTRBaseClusterKeypadInput](./mtrbaseclusterkeypadinput.md)
  An interface for controlling a device like a TV using action commands such as UP, DOWN, and SELECT.
- [class MTRBaseClusterLocalizationConfiguration](./mtrbaseclusterlocalizationconfiguration.md)
  Language and unit configuration for a node.
- [class MTRBaseClusterLowPower](./mtrbaseclusterlowpower.md)
  An interface for managing low-power mode on a device.
- [class MTRBaseClusterMediaInput](./mtrbaseclustermediainput.md)
  An interface for controlling the input selector on a media device such as a TV.
- [class MTRBaseClusterMediaPlayback](./mtrbaseclustermediaplayback.md)
  An interface for controlling media playback on a media device such as a TV or speaker.
- [class MTRBaseClusterModeSelect](./mtrbaseclustermodeselect.md)
  An interface for selecting a mode from a list of supported options.
- [class MTRBaseClusterNetworkCommissioning](./mtrbaseclusternetworkcommissioning.md)
  An interface for configuring, enabling, and disabling network credentials and access on a Matter device.
- [class MTRBaseClusterOccupancySensing](./mtrbaseclusteroccupancysensing.md)
  An interface to occupancy sensing, including configuration and notifications of occupancy status.
- [class MTRBaseClusterOnOff](./mtrbaseclusteronoff.md)
  An interface for switching devices between on and off states.
- [class MTRBaseClusterOnOffSwitchConfiguration](./mtrbaseclusteronoffswitchconfiguration.md)
  An interface for configuring on and off switching devices.
- [class MTRBaseClusterOperationalCredentials](./mtrbaseclusteroperationalcredentials.md)
  An interface for adding and removing operational credentials on a commissionee or node, and for managing the associated fabrics.
- [class MTRBaseClusterPowerSource](./mtrbaseclusterpowersource.md)
  An interface that describes the configuration and capabilities of a physical power source that provides power to the node.
- [class MTRBaseClusterPowerSourceConfiguration](./mtrbaseclusterpowersourceconfiguration.md)
  An interface that describes the configuration and capabilities of a device’s power system.
- [class MTRBaseClusterPressureMeasurement](./mtrbaseclusterpressuremeasurement.md)
  An interface for reading pressure measurements.
- [class MTRBaseClusterPumpConfigurationAndControl](./mtrbaseclusterpumpconfigurationandcontrol.md)
  An interface for configuring and controlling pumps.
- [class MTRBaseClusterRelativeHumidityMeasurement](./mtrbaseclusterrelativehumiditymeasurement.md)
  An interface for reading relative humidity measurements.
- [class MTRBaseClusterSwitch](./mtrbaseclusterswitch.md)
  An interface to a switch device’s interactions, available as attributes for latching switches and as events for all switches.
- [class MTRBaseClusterTargetNavigator](./mtrbaseclustertargetnavigator.md)
  An interface for user experience (UX) navigation within a set of targets on a device or endpoint.
- [class MTRBaseClusterTemperatureMeasurement](./mtrbaseclustertemperaturemeasurement.md)
  An interface for reading temperature measurements.
- [class MTRBaseClusterThermostatUserInterfaceConfiguration](./mtrbaseclusterthermostatuserinterfaceconfiguration.md)
  An interface for configuring the user interface of a thermostat (which might be remote from the thermostat).
- [class MTRBaseClusterThreadNetworkDiagnostics](./mtrbaseclusterthreadnetworkdiagnostics.md)
  An interface to the Thread network diagnostic metrics that a node provides for diagnosing problems.
- [class MTRBaseClusterTimeFormatLocalization](./mtrbaseclustertimeformatlocalization.md)
  An interface for configuring the date and time format that a node uses to convey time information.
- [class MTRBaseClusterUnitLocalization](./mtrbaseclusterunitlocalization.md)
  An interface for configuring the units that a node uses to convey measurable values.
- [class MTRBaseClusterUnitTesting](./mtrbaseclusterunittesting.md)
  An interface to a test cluster that validates the generated cluster code.
- [class MTRBaseClusterUserLabel](./mtrbaseclusteruserlabel.md)
  An interface to the User Label cluster, which tags an endpoint with zero or more labels.
- [class MTRBaseClusterWakeOnLAN](./mtrbaseclusterwakeonlan-1df75.md)
  An interface for reading the MAC address of a device that supports the Wake-on-LAN protocol.
- [class MTRCluster](./mtrcluster.md)
- [class MTRThreadNetworkDiagnosticsClusterConnectionStatusEvent](./mtrthreadnetworkdiagnosticsclusterconnectionstatusevent.md)
- [class MTRTargetNavigatorClusterNavigateTargetParams](./mtrtargetnavigatorclusternavigatetargetparams.md)
  The parameters of the Navigate Target command in the Target Navigator cluster, which navigates the user interface to a target.
- [class MTRTargetNavigatorClusterNavigateTargetResponseParams](./mtrtargetnavigatorclusternavigatetargetresponseparams.md)
  The response that the Navigate Target command in the Target Navigator cluster returns, with a status and optional data.
- [class MTRTargetNavigatorClusterTargetInfoStruct](./mtrtargetnavigatorclustertargetinfostruct.md)
- [class MTRSetupPayload](./mtrsetuppayload.md)
- [class MTRNetworkCommissioningClusterScanNetworksResponseParams](./mtrnetworkcommissioningclusterscannetworksresponseparams.md)
  The response that the Scan Networks command in the Network Commissioning cluster returns, which carries the networks the device finds.
- [class MTRNetworkCommissioningClusterThreadInterfaceScanResult](./mtrnetworkcommissioningclusterthreadinterfacescanresult.md)
- [class MTRNetworkCommissioningClusterWiFiInterfaceScanResult](./mtrnetworkcommissioningclusterwifiinterfacescanresult.md)
- [class MTRMediaInputClusterShowInputStatusParams](./mtrmediainputclustershowinputstatusparams.md)
  The parameters of the Show Input Status command in the Media Input cluster, which displays the status of the input list on screen.
- [class MTRModeSelectClusterChangeToModeParams](./mtrmodeselectclusterchangetomodeparams.md)
  The parameters of the Change To Mode command in the Mode Select cluster, which sets the current mode to one of the supported modes.
- [class MTRModeSelectClusterModeOptionStruct](./mtrmodeselectclustermodeoptionstruct.md)
- [class MTRModeSelectClusterSemanticTagStruct](./mtrmodeselectclustersemantictagstruct.md)
- [class MTRNetworkCommissioningClusterAddOrUpdateThreadNetworkParams](./mtrnetworkcommissioningclusteraddorupdatethreadnetworkparams.md)
  The parameters of the Add Or Update Thread Network command in the Network Commissioning cluster, which sets credentials for a Thread network.
- [class MTRNetworkCommissioningClusterAddOrUpdateWiFiNetworkParams](./mtrnetworkcommissioningclusteraddorupdatewifinetworkparams.md)
  The parameters of the Add Or Update Wi-Fi Network command in the Network Commissioning cluster, which sets credentials for a Wi-Fi network.
- [class MTRNetworkCommissioningClusterConnectNetworkParams](./mtrnetworkcommissioningclusterconnectnetworkparams.md)
  The parameters of the Connect Network command in the Network Commissioning cluster, which connects to a network with stored credentials.
- [class MTRNetworkCommissioningClusterConnectNetworkResponseParams](./mtrnetworkcommissioningclusterconnectnetworkresponseparams.md)
  The response that the Connect Network command in the Network Commissioning cluster returns, which indicates whether the connection succeeded.
- [class MTRNetworkCommissioningClusterNetworkConfigResponseParams](./mtrnetworkcommissioningclusternetworkconfigresponseparams.md)
  The response that network configuration commands in the Network Commissioning cluster return, which carries a status and network index.
- [class MTRNetworkCommissioningClusterNetworkInfo](./mtrnetworkcommissioningclusternetworkinfo.md)
- [class MTRNetworkCommissioningClusterRemoveNetworkParams](./mtrnetworkcommissioningclusterremovenetworkparams.md)
  The parameters of the Remove Network command in the Network Commissioning cluster, which removes a network and its credentials.
- [class MTRNetworkCommissioningClusterReorderNetworkParams](./mtrnetworkcommissioningclusterreordernetworkparams.md)
  The parameters of the Reorder Network command in the Network Commissioning cluster, which changes the position of a network in the list.
- [class MTRNetworkCommissioningClusterScanNetworksParams](./mtrnetworkcommissioningclusterscannetworksparams.md)
  The parameters of the Scan Networks command in the Network Commissioning cluster, which finds the networks that a device sees as available.
- [class MTRIdentifyClusterTriggerEffectParams](./mtridentifyclustertriggereffectparams.md)
  The parameters of the Trigger Effect command in the Identify cluster, which triggers an identification effect on a device.
- [class MTRKeypadInputClusterSendKeyParams](./mtrkeypadinputclustersendkeyparams.md)
  The parameters of the Send Key command in the Keypad Input cluster, which sends a key code to a device.
- [class MTRKeypadInputClusterSendKeyResponseParams](./mtrkeypadinputclustersendkeyresponseparams.md)
  The response that the Send Key command in the Keypad Input cluster returns, which carries a status that indicates whether the device accepted the key.
- [class MTRLowPowerClusterSleepParams](./mtrlowpowerclustersleepparams.md)
  The parameters of the Sleep command in the Low Power cluster, which puts a device into low power mode.
- [class MTRMediaInputClusterHideInputStatusParams](./mtrmediainputclusterhideinputstatusparams.md)
  The parameters of the Hide Input Status command in the Media Input cluster, which hides the input list from the screen.
- [class MTRMediaInputClusterInputInfoStruct](./mtrmediainputclusterinputinfostruct.md)
- [class MTRMediaInputClusterRenameInputParams](./mtrmediainputclusterrenameinputparams.md)
  The parameters of the Rename Input command in the Media Input cluster, which renames the input at a specific index in the input list.
- [class MTRMediaInputClusterSelectInputParams](./mtrmediainputclusterselectinputparams.md)
  The parameters of the Select Input command in the Media Input cluster, which changes to the input at a specific index in the input list.
- [class MTRGroupKeyManagementClusterKeySetWriteParams](./mtrgroupkeymanagementclusterkeysetwriteparams.md)
  The parameters of the Key Set Write command in the Group Key Management cluster, which writes a new set of keys for a group key set ID.
- [struct MTRGroupsFeature](./mtrgroupsfeature.md)
- [class MTRGroupsClusterAddGroupIfIdentifyingParams](./mtrgroupsclusteraddgroupifidentifyingparams.md)
  The parameters of the Add Group If Identifying command in the Groups cluster, which adds an endpoint to a group only while it’s identifying.
- [class MTRGroupsClusterAddGroupParams](./mtrgroupsclusteraddgroupparams.md)
  The parameters of the Add Group command in the Groups cluster, which adds an endpoint to a group with an optional name.
- [class MTRGroupsClusterAddGroupResponseParams](./mtrgroupsclusteraddgroupresponseparams.md)
  The response that the Add Group command in the Groups cluster returns, which carries a status and the group ID.
- [class MTRGroupsClusterGetGroupMembershipParams](./mtrgroupsclustergetgroupmembershipparams.md)
  The parameters of the Get Group Membership command in the Groups cluster, which retrieves the groups that an endpoint belongs to.
- [class MTRGroupsClusterGetGroupMembershipResponseParams](./mtrgroupsclustergetgroupmembershipresponseparams.md)
  The response that the Get Group Membership command in the Groups cluster returns, which carries the remaining capacity and a list of group IDs.
- [class MTRGroupsClusterRemoveAllGroupsParams](./mtrgroupsclusterremoveallgroupsparams.md)
  The parameters of the Remove All Groups command in the Groups cluster, which removes an endpoint from all of its groups.
- [class MTRGroupsClusterRemoveGroupParams](./mtrgroupsclusterremovegroupparams.md)
  The parameters of the Remove Group command in the Groups cluster, which removes an endpoint from a group.
- [class MTRGroupsClusterRemoveGroupResponseParams](./mtrgroupsclusterremovegroupresponseparams.md)
  The response that the Remove Group command in the Groups cluster returns, which carries a status and the group ID.
- [class MTRGroupsClusterViewGroupParams](./mtrgroupsclusterviewgroupparams.md)
  The parameters of the View Group command in the Groups cluster, which retrieves the name of a group that an endpoint belongs to.
- [class MTRGroupsClusterViewGroupResponseParams](./mtrgroupsclusterviewgroupresponseparams.md)
  The response that the View Group command in the Groups cluster returns, which carries a status, the group ID, and the group name.
- [class MTRIdentifyClusterIdentifyParams](./mtridentifyclusteridentifyparams.md)
  The parameters of the Identify command in the Identify cluster, which makes a device identify itself for a set duration.
- [class MTRGeneralDiagnosticsClusterRadioFaultChangeEvent](./mtrgeneraldiagnosticsclusterradiofaultchangeevent.md)
- [class MTRGeneralDiagnosticsClusterTestEventTriggerParams](./mtrgeneraldiagnosticsclustertesteventtriggerparams.md)
  The parameters of the Test Event Trigger command in the General Diagnostics cluster, which certification tests use to trigger test-specific events.
- [class MTRGroupKeyManagementClusterGroupInfoMapStruct](./mtrgroupkeymanagementclustergroupinfomapstruct.md)
- [class MTRGroupKeyManagementClusterGroupKeyMapStruct](./mtrgroupkeymanagementclustergroupkeymapstruct.md)
- [class MTRGroupKeyManagementClusterGroupKeySetStruct](./mtrgroupkeymanagementclustergroupkeysetstruct.md)
- [class MTRGroupKeyManagementClusterKeySetReadAllIndicesParams](./mtrgroupkeymanagementclusterkeysetreadallindicesparams.md)
  The parameters of the Key Set Read All Indices command in the Group Key Management cluster, which lists the group key sets for the fabric.
- [class MTRGroupKeyManagementClusterKeySetReadAllIndicesResponseParams](./mtrgroupkeymanagementclusterkeysetreadallindicesresponseparams.md)
  The response that the Key Set Read All Indices command in the Group Key Management cluster returns, which carries the group key set IDs.
- [class MTRGroupKeyManagementClusterKeySetReadParams](./mtrgroupkeymanagementclusterkeysetreadparams.md)
  The parameters of the Key Set Read command in the Group Key Management cluster, which reads the group key set with a given ID.
- [class MTRGroupKeyManagementClusterKeySetReadResponseParams](./mtrgroupkeymanagementclusterkeysetreadresponseparams.md)
  The response that the Key Set Read command in the Group Key Management cluster returns, which carries the requested group key set.
- [class MTRGroupKeyManagementClusterKeySetRemoveParams](./mtrgroupkeymanagementclusterkeysetremoveparams.md)
  The parameters of the Key Set Remove command in the Group Key Management cluster, which removes the group key set with a given ID.
- [class MTRGeneralCommissioningClusterBasicCommissioningInfo](./mtrgeneralcommissioningclusterbasiccommissioninginfo.md)
- [class MTRGeneralCommissioningClusterCommissioningCompleteParams](./mtrgeneralcommissioningclustercommissioningcompleteparams.md)
  The parameters of the Commissioning Complete command in the General Commissioning cluster, which signals that commissioning steps are finished.
- [class MTRGeneralCommissioningClusterCommissioningCompleteResponseParams](./mtrgeneralcommissioningclustercommissioningcompleteresponseparams.md)
  The response that the Commissioning Complete command in the General Commissioning cluster returns, which carries an error code and debug text.
- [class MTRGeneralCommissioningClusterSetRegulatoryConfigParams](./mtrgeneralcommissioningclustersetregulatoryconfigparams.md)
  The parameters of the Set Regulatory Config command in the General Commissioning cluster, which sets the indoor or outdoor location and country code.
- [class MTRGeneralCommissioningClusterSetRegulatoryConfigResponseParams](./mtrgeneralcommissioningclustersetregulatoryconfigresponseparams.md)
  The response that the Set Regulatory Config command in the General Commissioning cluster returns, which carries an error code and debug text.
- [class MTRGeneralDiagnosticsClusterBootReasonEvent](./mtrgeneraldiagnosticsclusterbootreasonevent.md)
- [class MTRGeneralDiagnosticsClusterHardwareFaultChangeEvent](./mtrgeneraldiagnosticsclusterhardwarefaultchangeevent.md)
- [class MTRGeneralDiagnosticsClusterNetworkFaultChangeEvent](./mtrgeneraldiagnosticsclusternetworkfaultchangeevent.md)
- [class MTRGeneralDiagnosticsClusterNetworkInterface](./mtrgeneraldiagnosticsclusternetworkinterface.md)
- [class MTRElectricalMeasurementClusterGetMeasurementProfileResponseCommandParams](./mtrelectricalmeasurementclustergetmeasurementprofileresponsecommandparams.md)
  The response that the Get Measurement Profile command in the Electrical Measurement cluster returns, which carries an attribute’s profile intervals.
- [class MTRElectricalMeasurementClusterGetProfileInfoCommandParams](./mtrelectricalmeasurementclustergetprofileinfocommandparams.md)
  The parameters of the Get Profile Info command in the Electrical Measurement cluster, which retrieves a device’s power profiling information.
- [class MTRElectricalMeasurementClusterGetProfileInfoResponseCommandParams](./mtrelectricalmeasurementclustergetprofileinforesponsecommandparams.md)
  The response that the Get Profile Info command in the Electrical Measurement cluster returns, which lists the profiled attributes and period.
- [class MTREthernetNetworkDiagnosticsClusterResetCountsParams](./mtrethernetnetworkdiagnosticsclusterresetcountsparams.md)
  The parameters of the Reset Counts command in the Ethernet Network Diagnostics cluster, which resets the packet, error, and collision counts.
- [class MTRFixedLabelClusterLabelStruct](./mtrfixedlabelclusterlabelstruct.md)
- [class MTRGeneralCommissioningClusterArmFailSafeParams](./mtrgeneralcommissioningclusterarmfailsafeparams.md)
  The parameters of the Arm Fail Safe command in the General Commissioning cluster, which starts the fail-safe timer for a given duration.
- [class MTRGeneralCommissioningClusterArmFailSafeResponseParams](./mtrgeneralcommissioningclusterarmfailsaferesponseparams.md)
  The response that the Arm Fail Safe command in the General Commissioning cluster returns, which carries an error code and debug text.
- [class MTRContentLauncherClusterStyleInformationStruct](./mtrcontentlauncherclusterstyleinformationstruct.md)
- [class MTRDescriptorClusterDeviceTypeStruct](./mtrdescriptorclusterdevicetypestruct.md)
- [class MTRDiagnosticLogsClusterRetrieveLogsRequestParams](./mtrdiagnosticlogsclusterretrievelogsrequestparams.md)
  The parameters of the Retrieve Logs Request command in the Diagnostic Logs cluster, which requests diagnostic logs from a node.
- [class MTRDiagnosticLogsClusterRetrieveLogsResponseParams](./mtrdiagnosticlogsclusterretrievelogsresponseparams.md)
  The response that the Retrieve Logs Request command in the Diagnostic Logs cluster returns, which carries a status and log content.
- [class MTRContentLauncherClusterLaunchContentParams](./mtrcontentlauncherclusterlaunchcontentparams.md)
  The parameters of the Launch Content command in the Content Launcher cluster, which launches content that matches search criteria.
- [class MTRContentLauncherClusterLaunchURLParams](./mtrcontentlauncherclusterlaunchurlparams.md)
  The parameters of the Launch URL command in the Content Launcher cluster, which launches content from a URL.
- [class MTRContentLauncherClusterLauncherResponseParams](./mtrcontentlauncherclusterlauncherresponseparams.md)
  The response that the Launch Content and Launch URL commands in the Content Launcher cluster return, which carries a status and optional data.
- [class MTRContentLauncherClusterParameterStruct](./mtrcontentlauncherclusterparameterstruct.md)
- [class MTRAccessControlClusterAccessControlEntryChangedEvent](./mtraccesscontrolclusteraccesscontrolentrychangedevent.md)
- [class MTRAccessControlClusterAccessControlEntryStruct](./mtraccesscontrolclusteraccesscontrolentrystruct.md)
- [class MTRAccessControlClusterAccessControlExtensionChangedEvent](./mtraccesscontrolclusteraccesscontrolextensionchangedevent.md)
- [class MTRAccessControlClusterAccessControlExtensionStruct](./mtraccesscontrolclusteraccesscontrolextensionstruct.md)
- [class MTRAccessControlClusterTarget](./mtraccesscontrolclustertarget.md)
- [class MTRAccountLoginClusterGetSetupPINParams](./mtraccountloginclustergetsetuppinparams.md)
  The parameters of the Get Setup PIN command in the Account Login cluster, which requests a setup PIN for a matching user account.
- [class MTRAccountLoginClusterGetSetupPINResponseParams](./mtraccountloginclustergetsetuppinresponseparams.md)
  The response that the Get Setup PIN command in the Account Login cluster returns, which carries the setup PIN.
- [class MTRAccountLoginClusterLoginParams](./mtraccountloginclusterloginparams.md)
  The parameters of the Login command in the Account Login cluster, which lets a content app assume a commissionee’s user account.
- [class MTRAccountLoginClusterLogoutParams](./mtraccountloginclusterlogoutparams.md)
  The parameters of the Logout command in the Account Login cluster, which tells a content app to clear the current user account.
- [class MTRAdministratorCommissioningClusterOpenBasicCommissioningWindowParams](./mtradministratorcommissioningclusteropenbasiccommissioningwindowparams.md)
  The parameters of the Open Basic Commissioning Window command in the Administrator Commissioning cluster, which puts a node into commissioning mode.
- [class MTRAdministratorCommissioningClusterOpenCommissioningWindowParams](./mtradministratorcommissioningclusteropencommissioningwindowparams.md)
  The parameters of the Open Commissioning Window command in the Administrator Commissioning cluster, which puts a node into commissioning mode.
- [class MTRAdministratorCommissioningClusterRevokeCommissioningParams](./mtradministratorcommissioningclusterrevokecommissioningparams.md)
  The parameters of the Revoke Commissioning command in the Administrator Commissioning cluster, which revokes an open commissioning window.
- [class MTRApplicationBasicClusterApplicationStruct](./mtrapplicationbasicclusterapplicationstruct.md)
- [class MTRAudioOutputClusterOutputInfoStruct](./mtraudiooutputclusteroutputinfostruct.md)
- [class MTRAudioOutputClusterRenameOutputParams](./mtraudiooutputclusterrenameoutputparams.md)
  The parameters of the Rename Output command in the Audio Output cluster, which renames the output at a specific index.
- [class MTRAudioOutputClusterSelectOutputParams](./mtraudiooutputclusterselectoutputparams.md)
  The parameters of the Select Output command in the Audio Output cluster, which changes the device’s output to the one at a specific index.
- [class MTRBarrierControlClusterBarrierControlGoToPercentParams](./mtrbarriercontrolclusterbarriercontrolgotopercentparams.md)
  The parameters of the Barrier Control Go To Percent command in the Barrier Control cluster, which moves a barrier to a percentage open.
- [class MTRBarrierControlClusterBarrierControlStopParams](./mtrbarriercontrolclusterbarriercontrolstopparams.md)
  The parameters of the Barrier Control Stop command in the Barrier Control cluster, which stops a moving barrier.
- [class MTRBasicInformationClusterCapabilityMinimaStruct](./mtrbasicinformationclustercapabilityminimastruct.md)
- [class MTRBasicInformationClusterLeaveEvent](./mtrbasicinformationclusterleaveevent.md)
- [class MTRBasicInformationClusterReachableChangedEvent](./mtrbasicinformationclusterreachablechangedevent.md)
- [class MTRBasicInformationClusterStartUpEvent](./mtrbasicinformationclusterstartupevent.md)
- [class MTRBindingClusterTargetStruct](./mtrbindingclustertargetstruct.md)
- [class MTRBooleanStateClusterStateChangeEvent](./mtrbooleanstateclusterstatechangeevent.md)
- [class MTRBridgedDeviceBasicInformationClusterReachableChangedEvent](./mtrbridgeddevicebasicinformationclusterreachablechangedevent.md)
- [class MTRBridgedDeviceBasicInformationClusterStartUpEvent](./mtrbridgeddevicebasicinformationclusterstartupevent.md)
- [class MTRCertificates](./mtrcertificates.md)
- [class MTRChannelClusterChangeChannelByNumberParams](./mtrchannelclusterchangechannelbynumberparams.md)
  The parameters of the Change Channel By Number command in the Channel cluster, which changes to the channel with a major and minor number.
- [class MTRChannelClusterChangeChannelParams](./mtrchannelclusterchangechannelparams.md)
  The parameters of the Change Channel command in the Channel cluster, which changes to the channel that matches a string.
- [class MTRChannelClusterChangeChannelResponseParams](./mtrchannelclusterchangechannelresponseparams.md)
  The response that the Change Channel command in the Channel cluster returns, which carries a match status and optional data.
- [class MTRChannelClusterChannelInfoStruct](./mtrchannelclusterchannelinfostruct.md)
- [class MTRChannelClusterLineupInfoStruct](./mtrchannelclusterlineupinfostruct.md)
- [class MTRChannelClusterSkipChannelParams](./mtrchannelclusterskipchannelparams.md)
  The parameters of the Skip Channel command in the Channel cluster, which moves up or down the channel list by a number of channels.
- [class MTRClusterAccessControl](./mtrclusteraccesscontrol.md)
- [class MTRClusterAccountLogin](./mtrclusteraccountlogin.md)
- [class MTRClusterAdministratorCommissioning](./mtrclusteradministratorcommissioning.md)
- [class MTRClusterApplicationBasic](./mtrclusterapplicationbasic.md)
- [class MTRClusterApplicationLauncher](./mtrclusterapplicationlauncher.md)
- [class MTRClusterAudioOutput](./mtrclusteraudiooutput.md)
- [class MTRClusterBallastConfiguration](./mtrclusterballastconfiguration.md)
- [class MTRClusterBarrierControl](./mtrclusterbarriercontrol.md)
- [class MTRClusterBasicInformation](./mtrclusterbasicinformation.md)
- [class MTRClusterBinaryInputBasic](./mtrclusterbinaryinputbasic.md)
- [class MTRClusterBinding](./mtrclusterbinding.md)
- [class MTRClusterBooleanState](./mtrclusterbooleanstate.md)
- [class MTRClusterBridgedDeviceBasic](./mtrclusterbridgeddevicebasic.md)
- [class MTRClusterBridgedDeviceBasicInformation](./mtrclusterbridgeddevicebasicinformation.md)
- [class MTRClusterChannel](./mtrclusterchannel.md)
- [class MTRClusterColorControl](./mtrclustercolorcontrol.md)
- [class MTRClusterContentLauncher](./mtrclustercontentlauncher.md)
- [class MTRClusterDescriptor](./mtrclusterdescriptor.md)
- [class MTRClusterDiagnosticLogs](./mtrclusterdiagnosticlogs.md)
- [class MTRClusterDoorLock](./mtrclusterdoorlock.md)
- [class MTRClusterElectricalMeasurement](./mtrclusterelectricalmeasurement.md)
- [class MTRClusterEthernetNetworkDiagnostics](./mtrclusterethernetnetworkdiagnostics.md)
- [class MTRClusterFanControl](./mtrclusterfancontrol.md)
- [class MTRClusterFixedLabel](./mtrclusterfixedlabel.md)
- [class MTRClusterFlowMeasurement](./mtrclusterflowmeasurement.md)
- [class MTRClusterGeneralCommissioning](./mtrclustergeneralcommissioning.md)
- [class MTRClusterGeneralDiagnostics](./mtrclustergeneraldiagnostics.md)
- [class MTRClusterGroupKeyManagement](./mtrclustergroupkeymanagement.md)
- [class MTRClusterGroups](./mtrclustergroups.md)
- [class MTRClusterIdentify](./mtrclusteridentify.md)
- [class MTRClusterIlluminanceMeasurement](./mtrclusterilluminancemeasurement.md)
- [class MTRClusterKeypadInput](./mtrclusterkeypadinput.md)
- [class MTRClusterLevelControl](./mtrclusterlevelcontrol.md)
- [class MTRClusterLocalizationConfiguration](./mtrclusterlocalizationconfiguration.md)
- [class MTRClusterLowPower](./mtrclusterlowpower.md)
- [class MTRClusterMediaInput](./mtrclustermediainput.md)
- [class MTRClusterMediaPlayback](./mtrclustermediaplayback.md)
- [class MTRClusterModeSelect](./mtrclustermodeselect.md)
- [class MTRClusterNetworkCommissioning](./mtrclusternetworkcommissioning.md)
- [class MTRClusterOTASoftwareUpdateProvider](./mtrclusterotasoftwareupdateprovider-wrfu.md)
- [class MTRClusterOTASoftwareUpdateRequestor](./mtrclusterotasoftwareupdaterequestor-5qeao.md)
- [class MTRClusterOccupancySensing](./mtrclusteroccupancysensing.md)
- [class MTRClusterOnOff](./mtrclusteronoff.md)
- [class MTRClusterOnOffSwitchConfiguration](./mtrclusteronoffswitchconfiguration.md)
- [class MTRClusterOperationalCredentials](./mtrclusteroperationalcredentials.md)
- [class MTRClusterPowerSource](./mtrclusterpowersource.md)
- [class MTRClusterPowerSourceConfiguration](./mtrclusterpowersourceconfiguration.md)
- [class MTRClusterPressureMeasurement](./mtrclusterpressuremeasurement.md)
- [class MTRClusterPumpConfigurationAndControl](./mtrclusterpumpconfigurationandcontrol.md)
- [class MTRClusterRelativeHumidityMeasurement](./mtrclusterrelativehumiditymeasurement.md)
- [class MTRClusterSoftwareDiagnostics](./mtrclustersoftwarediagnostics.md)
- [class MTRClusterSwitch](./mtrclusterswitch.md)
- [class MTRClusterTargetNavigator](./mtrclustertargetnavigator.md)
- [class MTRClusterTemperatureMeasurement](./mtrclustertemperaturemeasurement.md)
- [class MTRClusterThermostat](./mtrclusterthermostat.md)
- [class MTRClusterThermostatUserInterfaceConfiguration](./mtrclusterthermostatuserinterfaceconfiguration.md)
- [class MTRClusterThreadNetworkDiagnostics](./mtrclusterthreadnetworkdiagnostics.md)
- [class MTRClusterTimeFormatLocalization](./mtrclustertimeformatlocalization.md)
- [class MTRClusterUnitLocalization](./mtrclusterunitlocalization.md)
- [class MTRClusterUnitTesting](./mtrclusterunittesting.md)
- [class MTRClusterUserLabel](./mtrclusteruserlabel.md)
- [class MTRClusterWakeOnLAN](./mtrclusterwakeonlan-6dyo6.md)
- [class MTRClusterWiFiNetworkDiagnostics](./mtrclusterwifinetworkdiagnostics.md)
- [class MTRClusterWindowCovering](./mtrclusterwindowcovering.md)
- [class MTRClusterActions](./mtrclusteractions.md)
- [class MTRBridgedDeviceBasicClusterLeaveEvent](./mtrbridgeddevicebasicclusterleaveevent.md)
- [class MTRBridgedDeviceBasicClusterReachableChangedEvent](./mtrbridgeddevicebasicclusterreachablechangedevent.md)
- [class MTRBridgedDeviceBasicClusterShutDownEvent](./mtrbridgeddevicebasicclustershutdownevent.md)
- [class MTRBridgedDeviceBasicClusterStartUpEvent](./mtrbridgeddevicebasicclusterstartupevent.md)
- [class MTRBridgedDeviceBasicInformationClusterLeaveEvent](./mtrbridgeddevicebasicinformationclusterleaveevent.md)
- [class MTRBridgedDeviceBasicInformationClusterShutDownEvent](./mtrbridgeddevicebasicinformationclustershutdownevent.md)
- [class MTRBasicInformationClusterShutDownEvent](./mtrbasicinformationclustershutdownevent.md)
- [class MTRClusterOtaSoftwareUpdateProvider](./mtrclusterotasoftwareupdateprovider-4p8us.md)
- [class MTRTestClusterClusterTestEnumsRequestParams](./mtrtestclusterclustertestenumsrequestparams.md)
  The parameters of the Test Enums Request command in the Unit Testing cluster, which sends a vendor ID and an enumeration value.
- [class MTRTestClusterClusterTestEnumsResponseParams](./mtrtestclusterclustertestenumsresponseparams.md)
  The response that the Test Enums Request command in the Unit Testing cluster returns, echoing a vendor ID and an enumeration value.
- [class MTRTestClusterClusterTestEventEvent](./mtrtestclusterclustertesteventevent.md)
- [class MTRTestClusterClusterTestFabricScoped](./mtrtestclusterclustertestfabricscoped.md)
- [class MTRTestClusterClusterTestFabricScopedEventEvent](./mtrtestclusterclustertestfabricscopedeventevent.md)
- [class MTRTestClusterClusterTestListInt8UArgumentRequestParams](./mtrtestclusterclustertestlistint8uargumentrequestparams.md)
  The parameters of the Test List Int8U Argument Request command in the Unit Testing cluster, which takes a list of 8-bit integers.
- [class MTRTestClusterClusterTestListInt8UReverseRequestParams](./mtrtestclusterclustertestlistint8ureverserequestparams.md)
  The parameters of the Test List Int8U Reverse Request command in the Unit Testing cluster, which reverses a list of 8-bit integers.
- [class MTRTestClusterClusterTestListInt8UReverseResponseParams](./mtrtestclusterclustertestlistint8ureverseresponseparams.md)
  The response that the Test List Int8U Reverse Request command in the Unit Testing cluster returns, with the reversed list.
- [class MTRTestClusterClusterTestListNestedStructListArgumentRequestParams](./mtrtestclusterclustertestlistnestedstructlistargumentrequestparams.md)
  The parameters of the Test List Nested Struct List Argument Request command in the Unit Testing cluster, which takes a list of nested structure lists.
- [class MTRTestClusterClusterTestListStructArgumentRequestParams](./mtrtestclusterclustertestliststructargumentrequestparams.md)
  The parameters of the Test List Struct Argument Request command in the Unit Testing cluster, which takes a list of structures.
- [class MTRTestClusterClusterTestListStructOctet](./mtrtestclusterclustertestliststructoctet.md)
- [class MTRTestClusterClusterTestNestedStructArgumentRequestParams](./mtrtestclusterclustertestnestedstructargumentrequestparams.md)
  The parameters of the Test Nested Struct Argument Request command in the Unit Testing cluster, which takes a nested structure.
- [class MTRTestClusterClusterTestNestedStructListArgumentRequestParams](./mtrtestclusterclustertestnestedstructlistargumentrequestparams.md)
  The parameters of the Test Nested Struct List Argument Request command in the Unit Testing cluster, which takes a nested structure list.
- [class MTRTestClusterClusterTestNotHandledParams](./mtrtestclusterclustertestnothandledparams.md)
  The parameters of the Test Not Handled command in the Unit Testing cluster, a command without parameters that the server doesn’t handle.
- [class MTRTestClusterClusterTestNullableOptionalRequestParams](./mtrtestclusterclustertestnullableoptionalrequestparams.md)
  The parameters of the Test Nullable Optional Request command in the Unit Testing cluster, which takes a nullable, optional argument.
- [class MTRTestClusterClusterTestNullableOptionalResponseParams](./mtrtestclusterclustertestnullableoptionalresponseparams.md)
  The response that the Test Nullable Optional Request command in the Unit Testing cluster returns, describing the argument it received.
- [class MTRTestClusterClusterTestParams](./mtrtestclusterclustertestparams.md)
  The parameters of the Test command in the Unit Testing cluster, which resets attribute storage to its default values.
- [class MTRTestClusterClusterTestSimpleArgumentRequestParams](./mtrtestclusterclustertestsimpleargumentrequestparams.md)
  The parameters of the Test Simple Argument Request command in the Unit Testing cluster, which takes a Boolean argument.
- [class MTRTestClusterClusterTestSimpleArgumentResponseParams](./mtrtestclusterclustertestsimpleargumentresponseparams.md)
  The response that the Test Simple Argument Request command in the Unit Testing cluster returns, with a Boolean value.
- [class MTRTestClusterClusterTestSimpleOptionalArgumentRequestParams](./mtrtestclusterclustertestsimpleoptionalargumentrequestparams.md)
  The parameters of the Test Simple Optional Argument Request command in the Unit Testing cluster, which takes an optional Boolean.
- [class MTRTestClusterClusterTestSpecificParams](./mtrtestclusterclustertestspecificparams.md)
  The parameters of the Test Specific command in the Unit Testing cluster, a command without parameters that has a specific response.
- [class MTRTestClusterClusterTestSpecificResponseParams](./mtrtestclusterclustertestspecificresponseparams.md)
  The response that the Test Specific command in the Unit Testing cluster returns, with a simple return value.
- [class MTRTestClusterClusterTestStructArgumentRequestParams](./mtrtestclusterclusterteststructargumentrequestparams.md)
  The parameters of the Test Struct Argument Request command in the Unit Testing cluster, which takes a structure argument.
- [class MTRTestClusterClusterTestStructArrayArgumentRequestParams](./mtrtestclusterclusterteststructarrayargumentrequestparams.md)
  The parameters of the Test Struct Array Argument Request command in the Unit Testing cluster, which takes several array arguments.
- [class MTRTestClusterClusterTestStructArrayArgumentResponseParams](./mtrtestclusterclusterteststructarrayargumentresponseparams.md)
  The response that the Test Struct Array Argument Request command in the Unit Testing cluster returns, with several array values.
- [class MTRTestClusterClusterTestUnknownCommandParams](./mtrtestclusterclustertestunknowncommandparams.md)
  The parameters of the Test Unknown Command command in the Unit Testing cluster, which servers don’t implement.
- [class MTRTestClusterClusterTimedInvokeRequestParams](./mtrtestclusterclustertimedinvokerequestparams.md)
  The parameters of the Timed Invoke Request command in the Unit Testing cluster, which succeeds when the invocation meets the timed-invoke requirements.
- [class MTRChannelClusterChannelInfo](./mtrchannelclusterchannelinfo.md)
- [class MTRChannelClusterLineupInfo](./mtrchannelclusterlineupinfo.md)
- [class MTRContentLauncherClusterStyleInformation](./mtrcontentlauncherclusterstyleinformation.md)
- [class MTRDescriptorClusterDeviceType](./mtrdescriptorclusterdevicetype.md)
- [class MTRContentLauncherClusterLaunchResponseParams](./mtrcontentlauncherclusterlaunchresponseparams.md)
  The response that the Launch Content and Launch URL commands in the Content Launcher cluster return, which carries a status and optional data.
- [class MTRContentLauncherClusterParameter](./mtrcontentlauncherclusterparameter.md)
- [class MTRAccessControlClusterAccessControlEntry](./mtraccesscontrolclusteraccesscontrolentry.md)
- [class MTRAccessControlClusterExtensionEntry](./mtraccesscontrolclusterextensionentry.md)
- [class MTRApplicationBasicClusterApplicationBasicApplication](./mtrapplicationbasicclusterapplicationbasicapplication.md)
- [class MTRAudioOutputClusterOutputInfo](./mtraudiooutputclusteroutputinfo.md)
- [class MTRTargetNavigatorClusterTargetInfo](./mtrtargetnavigatorclustertargetinfo.md)
- [class MTRMediaPlaybackClusterPlaybackPosition](./mtrmediaplaybackclusterplaybackposition.md)
- [class MTRMediaPlaybackClusterStopPlaybackParams](./mtrmediaplaybackclusterstopplaybackparams.md)
  The parameters of the Stop command in the Media Playback cluster, which stops media.
- [class MTRModeSelectClusterSemanticTag](./mtrmodeselectclustersemantictag.md)
- [class MTRMediaInputClusterInputInfo](./mtrmediainputclusterinputinfo.md)
- [class MTRDoorLockClusterDlCredential](./mtrdoorlockclusterdlcredential.md)
- [class MTRClusterWakeOnLan](./mtrclusterwakeonlan-6e8me.md)
- [class MTRClusterTestCluster](./mtrclustertestcluster.md)
- [class MTRClusterBasic](./mtrclusterbasic.md)
- [class MTRBasicClusterMfgSpecificPingParams](./mtrbasicclustermfgspecificpingparams.md)
  The parameters of the Mfg Specific Ping command, a manufacturer-specific extension to the Basic Information cluster that Matter no longer includes.
- [class MTRGeneralDiagnosticsClusterNetworkInterfaceType](./mtrgeneraldiagnosticsclusternetworkinterfacetype.md)
- [class MTRManualSetupPayloadParser](./mtrmanualsetuppayloadparser.md)
- [class MTRClusterOtaSoftwareUpdateRequestor](./mtrclusterotasoftwareupdaterequestor-22dfp.md)
- [class MTRBaseClusterBasic](./mtrbaseclusterbasic.md)
  An interface to basic information about a node, such as its vendor ID, product ID, and serial number.
- [class MTRBaseClusterOtaSoftwareUpdateProvider](./mtrbaseclusterotasoftwareupdateprovider-2vync.md)
  An interface for reading the attributes of, and sending commands to, a node that acts as an over-the-air (OTA) software update provider.
- [class MTRBaseClusterOtaSoftwareUpdateRequestor](./mtrbaseclusterotasoftwareupdaterequestor-35vsy.md)
  An interface for reading the attributes of, and sending commands to, a node that acts as an over-the-air (OTA) software update requestor.
- [class MTRBaseClusterTestCluster](./mtrbaseclustertestcluster.md)
  An interface to a test cluster that validates the generated cluster code.
- [class MTRBaseClusterWakeOnLan](./mtrbaseclusterwakeonlan-1dp5d.md)
- [class MTRBasicClusterCapabilityMinimaStruct](./mtrbasicclustercapabilityminimastruct.md)
- [class MTRBasicClusterLeaveEvent](./mtrbasicclusterleaveevent.md)
- [class MTRBasicClusterReachableChangedEvent](./mtrbasicclusterreachablechangedevent.md)
- [class MTRBasicClusterShutDownEvent](./mtrbasicclustershutdownevent.md)
- [class MTRBasicClusterStartUpEvent](./mtrbasicclusterstartupevent.md)
### Data types
- [typealias MTRAsyncCallbackReadyHandler](./mtrasynccallbackreadyhandler.md)
  A handler that an asynchronous callback work queue calls when a work item is ready to run, passing the queue’s context and the retry count.
- [typealias MTRCSRDERBytes](./mtrcsrderbytes.md)
- [typealias MTRCertificateDERBytes](./mtrcertificatederbytes.md)
- [typealias MTRCertificateTLVBytes](./mtrcertificatetlvbytes.md)
- [typealias MTRDeviceControllerGetterHandler](./mtrdevicecontrollergetterhandler.md)
  A handler that receives a device controller identifier or an error from a remote object over XPC.
- [typealias MTRDeviceOpenCommissioningWindowHandler](./mtrdeviceopencommissioningwindowhandler.md)
  Handler for openCommissioningWindowWithSetupPasscode.
- [typealias MTRDeviceReportHandler](./mtrdevicereporthandler.md)
- [typealias MTRDeviceResponseHandler](./mtrdeviceresponsehandler.md)
- [typealias MTRDeviceResubscriptionScheduledHandler](./mtrdeviceresubscriptionscheduledhandler.md)
- [typealias MTRStatusCompletion](./mtrstatuscompletion.md)
  A handler that the framework calls when an operation completes, with an error if the operation fails.
- [typealias MTRSubscriptionEstablishedHandler](./mtrsubscriptionestablishedhandler.md)
  A handler that the framework calls after it establishes a subscription.
- [typealias MTRTLVBytes](./mtrtlvbytes.md)
- [typealias MTRValuesHandler](./mtrvalueshandler.md)
  A handler that receives the resulting values or an error from a device controller request over XPC.
- [typealias MTRXPCConnectBlock](./mtrxpcconnectblock.md)
  A handler that returns a connection to an XPC listener that serves shared device controllers.
- [typealias ResponseHandler](./responsehandler.md)
  A handler that receives a value or an error. The framework no longer uses this type.
- [typealias StatusCompletion](./statuscompletion.md)
  A handler that reports the completion of an operation, with an error if the operation fails.
- [typealias SubscriptionEstablishedHandler](./subscriptionestablishedhandler.md)
  A handler that the framework calls after it establishes a subscription.
- [typealias MTRDeviceConnectionCallback](./mtrdeviceconnectioncallback.md)
  A handler that receives the connected device or an error when a controller connects to a device.
- [typealias MTRNOCChainGenerationCompleteHandler](./mtrnocchaingenerationcompletehandler.md)
  A handler that receives a generated node operational certificate (NOC) chain, along with an optional identity protection key and admin subject.
### Constants
- [let MTRArrayValueType: String](./mtrarrayvaluetype.md)
- [let MTRAttributePathKey: String](./mtrattributepathkey.md)
- [let MTRBooleanValueType: String](./mtrbooleanvaluetype.md)
- [let MTRCommandPathKey: String](./mtrcommandpathkey.md)
- [let MTRContextTagKey: String](./mtrcontexttagkey.md)
- [let MTRDataKey: String](./mtrdatakey.md)
- [let MTRDoubleValueType: String](./mtrdoublevaluetype.md)
- [let MTRErrorDomain: String](./mtrerrordomain.md)
- [let MTRErrorKey: String](./mtrerrorkey.md)
- [let MTREventNumberKey: String](./mtreventnumberkey.md)
- [let MTREventPathKey: String](./mtreventpathkey.md)
- [let MTREventPriorityKey: String](./mtreventprioritykey.md)
- [let MTREventSystemUpTimeKey: String](./mtreventsystemuptimekey.md)
- [let MTREventTimeTypeKey: String](./mtreventtimetypekey.md)
- [let MTREventTimestampDateKey: String](./mtreventtimestampdatekey.md)
- [let MTRFloatValueType: String](./mtrfloatvaluetype.md)
- [let MTRInteractionErrorDomain: String](./mtrinteractionerrordomain.md)
- [let MTRNullValueType: String](./mtrnullvaluetype.md)
- [let MTROctetStringValueType: String](./mtroctetstringvaluetype.md)
- [let MTRSignedIntegerValueType: String](./mtrsignedintegervaluetype.md)
- [let MTRSizeThreadMasterKey: Int](./mtrsizethreadmasterkey.md)
- [let MTRSizeThreadNetworkName: Int](./mtrsizethreadnetworkname.md)
  The expected lengths of each of the NSData fields in the MTRThreadOperationalDataset
- [let MTRSizeThreadPANID: Int](./mtrsizethreadpanid.md)
- [let MTRSizeThreadPSKc: Int](./mtrsizethreadpskc.md)
- [let MTRStructureValueType: String](./mtrstructurevaluetype.md)
- [let MTRTypeKey: String](./mtrtypekey.md)
- [let MTRUTF8StringValueType: String](./mtrutf8stringvaluetype.md)
- [let MTRUnsignedIntegerValueType: String](./mtrunsignedintegervaluetype.md)
- [let MTRValueKey: String](./mtrvaluekey.md)
- [let MTRSizeThreadExtendedPANID: Int](./mtrsizethreadextendedpanid-wb5c.md)
- [let MTRSizeThreadExtendedPanId: Int](./mtrsizethreadextendedpanid-2daa7.md)
### Structures
- [struct MTRApplicationLauncherFeature](./mtrapplicationlauncherfeature.md)
- [struct MTRAudioOutputFeature](./mtraudiooutputfeature.md)
- [struct MTRChannelFeature](./mtrchannelfeature.md)
- [struct MTRContentLauncherFeature](./mtrcontentlauncherfeature.md)
- [struct MTRContentLauncherSupportedStreamingProtocol](./mtrcontentlaunchersupportedstreamingprotocol.md)
- [struct MTRDiscoveryCapabilities](./mtrdiscoverycapabilities.md)
- [struct MTREthernetNetworkDiagnosticsFeature](./mtrethernetnetworkdiagnosticsfeature.md)
- [struct MTRFanControlFeature](./mtrfancontrolfeature.md)
- [struct MTRFanControlRockSupportMask](./mtrfancontrolrocksupportmask.md)
- [struct MTRFanControlWindSettingMask](./mtrfancontrolwindsettingmask.md)
- [struct MTRFanControlWindSupportMask](./mtrfancontrolwindsupportmask.md)
- [struct MTRGroupsGroupClusterFeature](./mtrgroupsgroupclusterfeature.md)
- [struct MTRInteractionError](./mtrinteractionerror.md)
- [struct MTRKeypadInputFeature](./mtrkeypadinputfeature.md)
- [struct MTRMediaInputFeature](./mtrmediainputfeature.md)
- [struct MTRMediaPlaybackFeature](./mtrmediaplaybackfeature.md)
- [struct MTRModeSelectFeature](./mtrmodeselectfeature.md)
- [struct MTRNetworkCommissioningFeature](./mtrnetworkcommissioningfeature.md)
- [struct MTRNetworkCommissioningWiFiSecurity](./mtrnetworkcommissioningwifisecurity.md)
- [struct MTROccupancySensingOccupancyBitmap](./mtroccupancysensingoccupancybitmap.md)
- [struct MTROccupancySensingOccupancySensorTypeBitmap](./mtroccupancysensingoccupancysensortypebitmap.md)
- [struct MTRPressureMeasurementPressureFeature](./mtrpressuremeasurementpressurefeature.md)
- [struct MTRSwitchFeature](./mtrswitchfeature.md)
- [struct MTRUnitLocalizationFeature](./mtrunitlocalizationfeature.md)
### Enumerations
- [enum MTRAccessControlAuthMode](./mtraccesscontrolauthmode.md)
- [enum MTRAccessControlChangeType](./mtraccesscontrolchangetype.md)
- [enum MTRAccessControlEntryAuthMode](./mtraccesscontrolentryauthmode.md)
- [enum MTRAccessControlEntryPrivilege](./mtraccesscontrolentryprivilege.md)
- [enum MTRAccessControlPrivilege](./mtraccesscontrolprivilege.md)
- [enum MTRAdministratorCommissioningCommissioningWindowStatus](./mtradministratorcommissioningcommissioningwindowstatus.md)
- [enum MTRAdministratorCommissioningStatusCode](./mtradministratorcommissioningstatuscode.md)
- [enum MTRApplicationBasicApplicationStatus](./mtrapplicationbasicapplicationstatus.md)
- [enum MTRApplicationLauncherStatus](./mtrapplicationlauncherstatus.md)
- [enum MTRAttributeIDType](./mtrattributeidtype.md)
- [struct MTRAudioOutputFeature](./mtraudiooutputfeature.md)
- [enum MTRAudioOutputOutputType](./mtraudiooutputoutputtype.md)
- [enum MTRBasicInformationColor](./mtrbasicinformationcolor.md)
- [enum MTRBasicInformationProductFinish](./mtrbasicinformationproductfinish.md)
- [enum MTRBridgedDeviceBasicInformationColor](./mtrbridgeddevicebasicinformationcolor.md)
- [enum MTRBridgedDeviceBasicInformationProductFinish](./mtrbridgeddevicebasicinformationproductfinish.md)
- [struct MTRChannelFeature](./mtrchannelfeature.md)
- [enum MTRChannelLineupInfoType](./mtrchannellineupinfotype.md)
- [enum MTRChannelStatus](./mtrchannelstatus.md)
- [enum MTRClusterIDType](./mtrclusteridtype.md)
- [enum MTRCommandIDType](./mtrcommandidtype.md)
- [enum MTRCommissioningFlow](./mtrcommissioningflow.md)
- [enum MTRCommissioningStatus](./mtrcommissioningstatus.md)
- [enum MTRDeviceState](./mtrdevicestate.md)
- [enum MTRDiagnosticLogsIntent](./mtrdiagnosticlogsintent.md)
- [enum MTRDiagnosticLogsLogsIntent](./mtrdiagnosticlogslogsintent.md)
- [enum MTRDiagnosticLogsLogsStatus](./mtrdiagnosticlogslogsstatus.md)
- [enum MTRDiagnosticLogsLogsTransferProtocol](./mtrdiagnosticlogslogstransferprotocol.md)
- [enum MTRDiagnosticLogsStatus](./mtrdiagnosticlogsstatus.md)
- [enum MTRDiagnosticLogsTransferProtocol](./mtrdiagnosticlogstransferprotocol.md)
- [struct MTRDiscoveryCapabilities](./mtrdiscoverycapabilities.md)
- [enum MTRDoorLockDlAlarmCode](./mtrdoorlockdlalarmcode.md)
- [enum MTRDoorLockDlCredentialRule](./mtrdoorlockdlcredentialrule.md)
- [enum MTRDoorLockDlCredentialType](./mtrdoorlockdlcredentialtype.md)
- [enum MTRDoorLockDlDataOperationType](./mtrdoorlockdldataoperationtype.md)
- [enum MTRDoorLockDlDoorState](./mtrdoorlockdldoorstate.md)
- [enum MTRDoorLockDlLockDataType](./mtrdoorlockdllockdatatype.md)
- [enum MTRDoorLockDlLockOperationType](./mtrdoorlockdllockoperationtype.md)
- [enum MTRDoorLockDlOperatingMode](./mtrdoorlockdloperatingmode.md)
- [enum MTRDoorLockDlOperationError](./mtrdoorlockdloperationerror.md)
- [enum MTRDoorLockDlOperationSource](./mtrdoorlockdloperationsource.md)
- [enum MTRDoorLockDlUserStatus](./mtrdoorlockdluserstatus.md)
- [enum MTRDoorLockDlUserType](./mtrdoorlockdlusertype.md)
- [enum MTRDoorLockOperationEventCode](./mtrdoorlockoperationeventcode.md)
- [enum MTRDoorLockProgrammingEventCode](./mtrdoorlockprogrammingeventcode.md)
- [enum MTRDoorLockSetPinOrIdStatus](./mtrdoorlocksetpinoridstatus.md)
- [struct MTREthernetNetworkDiagnosticsFeature](./mtrethernetnetworkdiagnosticsfeature.md)
- [enum MTREthernetNetworkDiagnosticsPHYRate](./mtrethernetnetworkdiagnosticsphyrate.md)
- [enum MTREthernetNetworkDiagnosticsPHYRateType](./mtrethernetnetworkdiagnosticsphyratetype.md)
- [enum MTREventIDType](./mtreventidtype.md)
- [enum MTREventPriority](./mtreventpriority.md)
- [enum MTREventTimeType](./mtreventtimetype.md)
- [enum MTRFanControlFanModeSequenceType](./mtrfancontrolfanmodesequencetype.md)
- [enum MTRFanControlFanModeType](./mtrfancontrolfanmodetype.md)
- [struct MTRFanControlFeature](./mtrfancontrolfeature.md)
- [struct MTRFanControlRockSupportMask](./mtrfancontrolrocksupportmask.md)
- [struct MTRFanControlWindSettingMask](./mtrfancontrolwindsettingmask.md)
- [struct MTRFanControlWindSupportMask](./mtrfancontrolwindsupportmask.md)
- [enum MTRGeneralCommissioningCommissioningError](./mtrgeneralcommissioningcommissioningerror.md)
- [enum MTRGeneralCommissioningRegulatoryLocationType](./mtrgeneralcommissioningregulatorylocationtype.md)
- [enum MTRGeneralDiagnosticsBootReason](./mtrgeneraldiagnosticsbootreason.md)
- [enum MTRGeneralDiagnosticsBootReasonType](./mtrgeneraldiagnosticsbootreasontype.md)
- [enum MTRGeneralDiagnosticsHardwareFault](./mtrgeneraldiagnosticshardwarefault.md)
- [enum MTRGeneralDiagnosticsHardwareFaultType](./mtrgeneraldiagnosticshardwarefaulttype.md)
- [enum MTRGeneralDiagnosticsInterfaceType](./mtrgeneraldiagnosticsinterfacetype.md)
- [enum MTRGeneralDiagnosticsNetworkFault](./mtrgeneraldiagnosticsnetworkfault.md)
- [enum MTRGeneralDiagnosticsNetworkFaultType](./mtrgeneraldiagnosticsnetworkfaulttype.md)
- [enum MTRGeneralDiagnosticsRadioFault](./mtrgeneraldiagnosticsradiofault.md)
- [enum MTRGeneralDiagnosticsRadioFaultType](./mtrgeneraldiagnosticsradiofaulttype.md)
- [enum MTRGroupKeyManagementGroupKeySecurityPolicy](./mtrgroupkeymanagementgroupkeysecuritypolicy.md)
- [struct MTRGroupsFeature](./mtrgroupsfeature.md)
- [struct MTRGroupsGroupClusterFeature](./mtrgroupsgroupclusterfeature.md)
- [enum MTRIdentifyEffectIdentifier](./mtridentifyeffectidentifier.md)
- [enum MTRIdentifyEffectVariant](./mtridentifyeffectvariant.md)
- [enum MTRIdentifyType](./mtridentifytype.md)
- [enum MTRIlluminanceMeasurementLightSensorType](./mtrilluminancemeasurementlightsensortype.md)
- [MTRInteractionError.Code](./mtrinteractionerror/code.md)
- [enum MTRKeypadInputCecKeyCode](./mtrkeypadinputceckeycode-85trg.md)
- [struct MTRKeypadInputFeature](./mtrkeypadinputfeature.md)
- [enum MTRKeypadInputStatus](./mtrkeypadinputstatus.md)
- [enum MTRLogType](./mtrlogtype.md)
- [struct MTRMediaInputFeature](./mtrmediainputfeature.md)
- [enum MTRMediaInputInputType](./mtrmediainputinputtype.md)
- [struct MTRMediaPlaybackFeature](./mtrmediaplaybackfeature.md)
- [enum MTRMediaPlaybackPlaybackState](./mtrmediaplaybackplaybackstate.md)
- [enum MTRMediaPlaybackStatus](./mtrmediaplaybackstatus.md)
- [struct MTRModeSelectFeature](./mtrmodeselectfeature.md)
- [struct MTRNetworkCommissioningFeature](./mtrnetworkcommissioningfeature.md)
- [enum MTRNetworkCommissioningStatus](./mtrnetworkcommissioningstatus.md)
- [enum MTRNetworkCommissioningWiFiBand](./mtrnetworkcommissioningwifiband.md)
- [struct MTRNetworkCommissioningWiFiSecurity](./mtrnetworkcommissioningwifisecurity.md)
- [struct MTROccupancySensingOccupancyBitmap](./mtroccupancysensingoccupancybitmap.md)
- [enum MTROccupancySensingOccupancySensorType](./mtroccupancysensingoccupancysensortype.md)
- [struct MTROccupancySensingOccupancySensorTypeBitmap](./mtroccupancysensingoccupancysensortypebitmap.md)
- [enum MTROnOffDelayedAllOffEffectVariant](./mtronoffdelayedalloffeffectvariant.md)
- [enum MTROnOffDyingLightEffectVariant](./mtronoffdyinglighteffectvariant.md)
- [enum MTROnOffEffectIdentifier](./mtronoffeffectidentifier.md)
- [enum MTROnOffStartUpOnOff](./mtronoffstartuponoff.md)
- [enum MTROnboardingPayloadType](./mtronboardingpayloadtype.md)
- [enum MTROperationalCredentialsCertificateChainType](./mtroperationalcredentialscertificatechaintype.md)
- [enum MTROperationalCredentialsNodeOperationalCertStatus](./mtroperationalcredentialsnodeoperationalcertstatus.md)
- [enum MTROperationalCredentialsOperationalCertStatus](./mtroperationalcredentialsoperationalcertstatus.md)
- [enum MTROptionalQRCodeInfoType](./mtroptionalqrcodeinfotype.md)
- [enum MTRPairingStatus](./mtrpairingstatus.md)
- [enum MTRPowerSourceBatApprovedChemistry](./mtrpowersourcebatapprovedchemistry.md)
- [enum MTRPowerSourceBatChargeFault](./mtrpowersourcebatchargefault.md)
- [enum MTRPowerSourceBatChargeLevel](./mtrpowersourcebatchargelevel.md)
- [enum MTRPowerSourceBatChargeState](./mtrpowersourcebatchargestate.md)
- [enum MTRPowerSourceBatCommonDesignation](./mtrpowersourcebatcommondesignation.md)
- [enum MTRPowerSourceBatFault](./mtrpowersourcebatfault.md)
- [enum MTRPowerSourceBatReplaceability](./mtrpowersourcebatreplaceability.md)
- [struct MTRPowerSourceFeature](./mtrpowersourcefeature.md)
- [enum MTRPowerSourceStatus](./mtrpowersourcestatus.md)
- [enum MTRPowerSourceWiredCurrentType](./mtrpowersourcewiredcurrenttype.md)
- [enum MTRPowerSourceWiredFault](./mtrpowersourcewiredfault.md)
- [struct MTRPressureMeasurementFeature](./mtrpressuremeasurementfeature.md)
- [struct MTRPressureMeasurementPressureFeature](./mtrpressuremeasurementpressurefeature.md)
- [enum MTRPumpConfigurationAndControlControlMode](./mtrpumpconfigurationandcontrolcontrolmode.md)
- [struct MTRPumpConfigurationAndControlFeature](./mtrpumpconfigurationandcontrolfeature.md)
- [enum MTRPumpConfigurationAndControlOperationMode](./mtrpumpconfigurationandcontroloperationmode.md)
- [enum MTRPumpConfigurationAndControlPumpControlMode](./mtrpumpconfigurationandcontrolpumpcontrolmode.md)
- [enum MTRPumpConfigurationAndControlPumpOperationMode](./mtrpumpconfigurationandcontrolpumpoperationmode.md)
- [struct MTRSwitchFeature](./mtrswitchfeature.md)
- [enum MTRTargetNavigatorStatus](./mtrtargetnavigatorstatus.md)
- [enum MTRTestClusterSimple](./mtrtestclustersimple.md)
- [enum MTRThermostatControlSequence](./mtrthermostatcontrolsequence.md)
- [enum MTRThermostatRunningMode](./mtrthermostatrunningmode.md)
- [enum MTRThermostatSetpointAdjustMode](./mtrthermostatsetpointadjustmode.md)
- [enum MTRThermostatSystemMode](./mtrthermostatsystemmode.md)
- [enum MTRThreadNetworkDiagnosticsThreadConnectionStatus](./mtrthreadnetworkdiagnosticsthreadconnectionstatus.md)
- [enum MTRTransportType](./mtrtransporttype.md)
- [struct MTRUnitLocalizationFeature](./mtrunitlocalizationfeature.md)
- [enum MTRUnitLocalizationTempUnit](./mtrunitlocalizationtempunit.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/clusters)*