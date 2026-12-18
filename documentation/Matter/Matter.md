# Matter

**Framework**: Matter  
**Kind**: module  
**Role**: Framework

Communicate with and control smart home devices from a variety of manufacturers.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+
- watchOS 9.0+

## Overview

The [Matter](https://csa-iot.org/all-solutions/matter/) smart home connectivity standard enables interoperability between various smart home devices and ecosystems. Use  [MatterSupport](../MatterSupport/MatterSupport.md)  to bring accessories onto a local network, then commission and control those accessories using Matter.

![A diagram showing communication between Matter and non-Matter devices within a home. At the center is a Matter-enabled iOS device that connects to a Matter garage door controller on the left and a Matter light switch on the right. The Matter light switch connects to a Matter lamp controller. There are also non-Matter devices in the diagram: an outlet switch, a HomePod, and an Apple TV.](https://developer.apple.com/tutorials/images/com.apple.matter/media-4199669@2x.png)

To access a Matter accessory on a network, you must commission it. Commissioning provides credentials to enable secure communication and performs initial accessory configuration. Once you commission an accessory, it exposes areas of functionality called clusters that you use to control it. For example, a light exposes the On/Off cluster to control whether it’s on or off. A dimmable light also exposes the Level Control cluster to control its brightness.

## Topics

### Matter device onboarding
- [Onboarding a Matter device](./onboarding-a-matter-device.md)
  Prepare your app to discover and control a Matter device.
### Matter device interactions
- [Controller initialization](./controller-initialization.md)
  Initialize the object that controls Matter accessories.
- [Accessory commissioning](./accessory-commissioning.md)
  Commission a Matter accessory onto a network.
- [Accessory control](./accessory-control.md)
  Communicate with commissioned Matter accessories.
- [Clusters](./clusters.md)
  Interact with groups of related functionality that Matter accessories expose.
### Reference
- [Other symbols](./other-symbols.md)
- [Matter Constants](./matter-constants.md)
- [Matter Functions](./matter-functions.md)
### Classes
- [class MTRAccessControlClusterAccessRestrictionEntryStruct](./mtraccesscontrolclusteraccessrestrictionentrystruct.md)
- [class MTRAccessControlClusterAccessRestrictionStruct](./mtraccesscontrolclusteraccessrestrictionstruct.md)
- [class MTRAccessControlClusterCommissioningAccessRestrictionEntryStruct](./mtraccesscontrolclustercommissioningaccessrestrictionentrystruct.md)
- [class MTRAccessControlClusterFabricRestrictionReviewUpdateEvent](./mtraccesscontrolclusterfabricrestrictionreviewupdateevent.md)
- [class MTRAccessControlClusterReviewFabricRestrictionsParams](./mtraccesscontrolclusterreviewfabricrestrictionsparams.md)
  The parameters of the Review Fabric Restrictions command in the Access Control cluster, which requests a review of the fabric’s access restrictions.
- [class MTRAccessControlClusterReviewFabricRestrictionsResponseParams](./mtraccesscontrolclusterreviewfabricrestrictionsresponseparams.md)
  The response that the Review Fabric Restrictions command in the Access Control cluster returns, which carries a token for tracking the review.
- [class MTRAccountLoginClusterLoggedOutEvent](./mtraccountloginclusterloggedoutevent.md)
- [class MTRAttributeValueWaiter](./mtrattributevaluewaiter.md)
- [class MTRBaseClusterCommissionerControl](./mtrbaseclustercommissionercontrol.md)
  An interface that lets a client request the commissioning of itself or other nodes onto a fabric that the cluster server can commission onto.
- [class MTRBaseClusterContentAppObserver](./mtrbaseclustercontentappobserver.md)
  An interface for sending targeted commands to an observer of a content app on a video player device.
- [class MTRBaseClusterDeviceEnergyManagement](./mtrbaseclusterdeviceenergymanagement.md)
  An interface for managing the power draw of a device.
- [class MTRBaseClusterDeviceEnergyManagementMode](./mtrbaseclusterdeviceenergymanagementmode.md)
  An interface for selecting a device energy management mode from a list of supported options.
- [class MTRBaseClusterDishwasherAlarm](./mtrbaseclusterdishwasheralarm.md)
  An interface for configuring the alarms of a dishwasher.
- [class MTRBaseClusterDishwasherMode](./mtrbaseclusterdishwashermode.md)
  An interface for selecting a dishwasher mode from a list of supported options.
- [class MTRBaseClusterEnergyEVSE](./mtrbaseclusterenergyevse.md)
  An interface for managing electric vehicle supply equipment (EVSE).
- [class MTRBaseClusterEnergyEVSEMode](./mtrbaseclusterenergyevsemode.md)
  An interface for selecting an electric vehicle supply equipment (EVSE) mode from a list of supported options.
- [class MTRBaseClusterICDManagement](./mtrbaseclustericdmanagement.md)
  An interface that ensures listed clients receive a notification when an intermittently connected device (ICD) is available for communication.
- [class MTRBaseClusterLaundryDryerControls](./mtrbaseclusterlaundrydryercontrols.md)
  An interface for accessing the options that apply to the operation of a laundry dryer.
- [class MTRBaseClusterLaundryWasherControls](./mtrbaseclusterlaundrywashercontrols.md)
  An interface for remotely monitoring and controlling the functionality of a washing device, such as a washing machine.
- [class MTRBaseClusterLaundryWasherMode](./mtrbaseclusterlaundrywashermode.md)
  An interface for selecting a laundry washer mode from a list of supported options.
- [class MTRBaseClusterMessages](./mtrbaseclustermessages.md)
  An interface for sending messages for a device to present.
- [class MTRBaseClusterMicrowaveOvenControl](./mtrbaseclustermicrowaveovencontrol.md)
  An interface for configuring the controls of a microwave oven and reading its cooking statistics.
- [class MTRBaseClusterMicrowaveOvenMode](./mtrbaseclustermicrowaveovenmode.md)
  An interface for selecting a microwave oven mode from a list of supported options.
- [class MTRBaseClusterOvenCavityOperationalState](./mtrbaseclusterovencavityoperationalstate.md)
  An interface for remotely monitoring and, where supported, changing the operational state of an oven.
- [class MTRBaseClusterOvenMode](./mtrbaseclusterovenmode.md)
  An interface for selecting an oven mode from a list of supported options.
- [class MTRBaseClusterPowerTopology](./mtrbaseclusterpowertopology.md)
  An interface for expressing how power flows between endpoints.
- [class MTRBaseClusterRefrigeratorAlarm](./mtrbaseclusterrefrigeratoralarm.md)
  An interface for configuring the alarms of a refrigerator.
- [class MTRBaseClusterRefrigeratorAndTemperatureControlledCabinetMode](./mtrbaseclusterrefrigeratorandtemperaturecontrolledcabinetmode.md)
  An interface for selecting a refrigerator or temperature-controlled cabinet mode from a list of supported options.
- [class MTRBaseClusterServiceArea](./mtrbaseclusterservicearea.md)
  An interface for controlling the areas where a device operates and for querying the area that it’s servicing.
- [class MTRBaseClusterTemperatureControl](./mtrbaseclustertemperaturecontrol.md)
  An interface for configuring temperature control and reading temperature.
- [class MTRBaseClusterThreadBorderRouterManagement](./mtrbaseclusterthreadborderroutermanagement.md)
  An interface for managing the Thread network of a Thread border router.
- [class MTRBaseClusterThreadNetworkDirectory](./mtrbaseclusterthreadnetworkdirectory.md)
  An interface for managing the names and credentials of Thread networks visible to the user.
- [class MTRBaseClusterTimeSynchronization](./mtrbaseclustertimesynchronization.md)
  An interface for synchronizing a node’s time.
- [class MTRBaseClusterWaterHeaterManagement](./mtrbaseclusterwaterheatermanagement.md)
  An interface for controlling the operation of a hot water heating appliance to support energy management.
- [class MTRBaseClusterWaterHeaterMode](./mtrbaseclusterwaterheatermode.md)
  An interface for selecting a water heater mode from a list of supported options.
- [class MTRBaseClusterWiFiNetworkManagement](./mtrbaseclusterwifinetworkmanagement.md)
  An interface for retrieving operational information about a managed Wi-Fi network.
- [class MTRBridgedDeviceBasicInformationClusterActiveChangedEvent](./mtrbridgeddevicebasicinformationclusteractivechangedevent.md)
- [class MTRBridgedDeviceBasicInformationClusterKeepActiveParams](./mtrbridgeddevicebasicinformationclusterkeepactiveparams.md)
  The parameters of the Keep Active command in the Bridged Device Basic Information cluster, which keeps a bridged device active for a duration.
- [class MTRChannelClusterCancelRecordProgramParams](./mtrchannelclustercancelrecordprogramparams.md)
  The parameters of the Cancel Record Program command in the Channel cluster, which cancels the recording of a program or series.
- [class MTRChannelClusterChannelPagingStruct](./mtrchannelclusterchannelpagingstruct.md)
- [class MTRChannelClusterGetProgramGuideParams](./mtrchannelclustergetprogramguideparams.md)
  The parameters of the Get Program Guide command in the Channel cluster, which retrieves program guide entries that match filter criteria.
- [class MTRChannelClusterPageTokenStruct](./mtrchannelclusterpagetokenstruct.md)
- [class MTRChannelClusterProgramCastStruct](./mtrchannelclusterprogramcaststruct.md)
- [class MTRChannelClusterProgramCategoryStruct](./mtrchannelclusterprogramcategorystruct.md)
- [class MTRChannelClusterProgramGuideResponseParams](./mtrchannelclusterprogramguideresponseparams.md)
  The response that the Get Program Guide command in the Channel cluster returns, which carries a list of programs and paging tokens.
- [class MTRChannelClusterProgramStruct](./mtrchannelclusterprogramstruct.md)
- [class MTRChannelClusterRecordProgramParams](./mtrchannelclusterrecordprogramparams.md)
  The parameters of the Record Program command in the Channel cluster, which records a program or series when it goes live.
- [class MTRChannelClusterSeriesInfoStruct](./mtrchannelclusterseriesinfostruct.md)
- [class MTRClusterCommissionerControl](./mtrclustercommissionercontrol.md)
  Cluster Commissioner Control Supports the ability for clients to request the commissioning of themselves or other nodes onto a fabric which the cluster server can commission onto.
- [class MTRClusterContentAppObserver](./mtrclustercontentappobserver.md)
  Cluster Content App Observer This cluster provides an interface for sending targeted commands to an Observer of a Content App on a Video Player device such as a Streaming Media Player, Smart TV or Smart Screen. The cluster server for Content App Observer is implemented by an endpoint that communicates with a Content App, such as a Casting Video Client. The cluster client for Content App Observer is implemented by a Content App endpoint. A Content App is informed of the NodeId of an Observer when a binding is set on the Content App. The Content App can then send the ContentAppMessage to the Observer (server cluster), and the Observer responds with a ContentAppMessageResponse.
- [class MTRClusterDeviceEnergyManagement](./mtrclusterdeviceenergymanagement.md)
  Cluster Device Energy Management This cluster allows a client to manage the power draw of a device. An example of such a client could be an Energy Management System (EMS) which controls an Energy Smart Appliance (ESA).
- [class MTRClusterDeviceEnergyManagementMode](./mtrclusterdeviceenergymanagementmode.md)
  Cluster Device Energy Management Mode Attributes and commands for selecting a mode from a list of supported options.
- [class MTRClusterDishwasherAlarm](./mtrclusterdishwasheralarm.md)
  Cluster Dishwasher Alarm Attributes and commands for configuring the Dishwasher alarm.
- [class MTRClusterDishwasherMode](./mtrclusterdishwashermode.md)
  Cluster Dishwasher Mode Attributes and commands for selecting a mode from a list of supported options.
- [class MTRClusterEnergyEVSE](./mtrclusterenergyevse.md)
  Cluster Energy EVSE Electric Vehicle Supply Equipment (EVSE) is equipment used to charge an Electric Vehicle (EV) or Plug-In Hybrid Electric Vehicle. This cluster provides an interface to the functionality of Electric Vehicle Supply Equipment (EVSE) management.
- [class MTRClusterEnergyEVSEMode](./mtrclusterenergyevsemode.md)
  Cluster Energy EVSE Mode Attributes and commands for selecting a mode from a list of supported options.
- [class MTRClusterICDManagement](./mtrclustericdmanagement.md)
  Cluster ICD Management Allows servers to ensure that listed clients are notified when a server is available for communication.
- [class MTRClusterLaundryDryerControls](./mtrclusterlaundrydryercontrols.md)
  Cluster Laundry Dryer Controls This cluster provides a way to access options associated with the operation of a laundry dryer device type.
- [class MTRClusterLaundryWasherControls](./mtrclusterlaundrywashercontrols.md)
  Cluster Laundry Washer Controls This cluster supports remotely monitoring and controlling the different types of functionality available to a washing device, such as a washing machine.
- [class MTRClusterLaundryWasherMode](./mtrclusterlaundrywashermode.md)
  Cluster Laundry Washer Mode Attributes and commands for selecting a mode from a list of supported options.
- [class MTRClusterMessages](./mtrclustermessages.md)
  Cluster Messages This cluster provides an interface for passing messages to be presented by a device.
- [class MTRClusterMicrowaveOvenControl](./mtrclustermicrowaveovencontrol.md)
  Cluster Microwave Oven Control Attributes and commands for configuring the microwave oven control, and reporting cooking stats.
- [class MTRClusterMicrowaveOvenMode](./mtrclustermicrowaveovenmode.md)
  Cluster Microwave Oven Mode Attributes and commands for selecting a mode from a list of supported options.
- [class MTRClusterOvenCavityOperationalState](./mtrclusterovencavityoperationalstate.md)
  Cluster Oven Cavity Operational State This cluster supports remotely monitoring and, where supported, changing the operational state of an Oven.
- [class MTRClusterOvenMode](./mtrclusterovenmode.md)
  Cluster Oven Mode Attributes and commands for selecting a mode from a list of supported options.
- [class MTRClusterPowerTopology](./mtrclusterpowertopology.md)
  Cluster Power Topology The Power Topology Cluster provides a mechanism for expressing how power is flowing between endpoints.
- [class MTRClusterRefrigeratorAlarm](./mtrclusterrefrigeratoralarm.md)
  Cluster Refrigerator Alarm Attributes and commands for configuring the Refrigerator alarm.
- [class MTRClusterRefrigeratorAndTemperatureControlledCabinetMode](./mtrclusterrefrigeratorandtemperaturecontrolledcabinetmode.md)
  Cluster Refrigerator And Temperature Controlled Cabinet Mode Attributes and commands for selecting a mode from a list of supported options.
- [class MTRClusterServiceArea](./mtrclusterservicearea.md)
  Cluster Service Area The Service Area cluster provides an interface for controlling the areas where a device should operate, and for querying the current area being serviced.
- [class MTRClusterTemperatureControl](./mtrclustertemperaturecontrol.md)
  Cluster Temperature Control Attributes and commands for configuring the temperature control, and reporting temperature.
- [class MTRClusterThreadBorderRouterManagement](./mtrclusterthreadborderroutermanagement.md)
  Cluster Thread Border Router Management Manage the Thread network of Thread Border Router
- [class MTRClusterThreadNetworkDirectory](./mtrclusterthreadnetworkdirectory.md)
  Cluster Thread Network Directory Manages the names and credentials of Thread networks visible to the user.
- [class MTRClusterTimeSynchronization](./mtrclustertimesynchronization.md)
  Cluster Time Synchronization Accurate time is required for a number of reasons, including scheduling, display and validating security materials.
- [class MTRClusterWaterHeaterManagement](./mtrclusterwaterheatermanagement.md)
  Cluster Water Heater Management This cluster is used to allow clients to control the operation of a hot water heating appliance so that it can be used with energy management.
- [class MTRClusterWaterHeaterMode](./mtrclusterwaterheatermode.md)
  Cluster Water Heater Mode Attributes and commands for selecting a mode from a list of supported options.
- [class MTRClusterWiFiNetworkManagement](./mtrclusterwifinetworkmanagement.md)
  Cluster Wi-Fi Network Management Functionality to retrieve operational information about a managed Wi-Fi network.
- [class MTRCommandWithRequiredResponse](./mtrcommandwithrequiredresponse.md)
  An object representing a single command to be invoked and the response required for the invoke to be considered successful.
- [class MTRCommissioneeInfo](./mtrcommissioneeinfo.md)
  Information read from the commissionee device during commissioning.
- [class MTRCommissionerControlClusterCommissionNodeParams](./mtrcommissionercontrolclustercommissionnodeparams.md)
  The parameters of the Commission Node command in the Commissioner Control cluster, which asks the server to commission an approved request.
- [class MTRCommissionerControlClusterCommissioningRequestResultEvent](./mtrcommissionercontrolclustercommissioningrequestresultevent.md)
- [class MTRCommissionerControlClusterRequestCommissioningApprovalParams](./mtrcommissionercontrolclusterrequestcommissioningapprovalparams.md)
  The parameters of the Request Commissioning Approval command in the Commissioner Control cluster, which requests approval to commission a node.
- [class MTRCommissionerControlClusterReverseOpenCommissioningWindowParams](./mtrcommissionercontrolclusterreverseopencommissioningwindowparams.md)
  The response that the Commission Node command in the Commissioner Control cluster returns, with values for opening a commissioning window.
- [class MTRCommissioningOperation](./mtrcommissioningoperation.md)
- [class MTRContentAppObserverClusterContentAppMessageParams](./mtrcontentappobserverclustercontentappmessageparams.md)
  The parameters of the Content App Message command in the Content App Observer cluster, which sends a message from a content app to an observer.
- [class MTRContentAppObserverClusterContentAppMessageResponseParams](./mtrcontentappobserverclustercontentappmessageresponseparams.md)
  The response that the Content App Message command in the Content App Observer cluster returns, with a status and optional data.
- [class MTRDataTypeAtomicAttributeStatusStruct](./mtrdatatypeatomicattributestatusstruct.md)
- [class MTRDataTypeLocationDescriptorStruct](./mtrdatatypelocationdescriptorstruct.md)
- [class MTRDeviceEnergyManagementClusterCancelPowerAdjustRequestParams](./mtrdeviceenergymanagementclustercancelpoweradjustrequestparams.md)
  The parameters of the Cancel Power Adjust Request command in the Device Energy Management cluster, which cancels a power adjustment.
- [class MTRDeviceEnergyManagementClusterCancelRequestParams](./mtrdeviceenergymanagementclustercancelrequestparams.md)
  The parameters of the Cancel Request command in the Device Energy Management cluster, which cancels a previous adjustment request.
- [class MTRDeviceEnergyManagementClusterConstraintsStruct](./mtrdeviceenergymanagementclusterconstraintsstruct.md)
- [class MTRDeviceEnergyManagementClusterCostStruct](./mtrdeviceenergymanagementclustercoststruct.md)
- [class MTRDeviceEnergyManagementClusterForecastStruct](./mtrdeviceenergymanagementclusterforecaststruct.md)
- [class MTRDeviceEnergyManagementClusterModifyForecastRequestParams](./mtrdeviceenergymanagementclustermodifyforecastrequestparams.md)
  The parameters of the Modify Forecast Request command in the Device Energy Management cluster, which adjusts the slots of a forecast.
- [class MTRDeviceEnergyManagementClusterPauseRequestParams](./mtrdeviceenergymanagementclusterpauserequestparams.md)
  The parameters of the Pause Request command in the Device Energy Management cluster, which temporarily pauses a device’s operation.
- [class MTRDeviceEnergyManagementClusterPausedEvent](./mtrdeviceenergymanagementclusterpausedevent.md)
- [class MTRDeviceEnergyManagementClusterPowerAdjustCapabilityStruct](./mtrdeviceenergymanagementclusterpoweradjustcapabilitystruct.md)
- [class MTRDeviceEnergyManagementClusterPowerAdjustEndEvent](./mtrdeviceenergymanagementclusterpoweradjustendevent.md)
- [class MTRDeviceEnergyManagementClusterPowerAdjustRequestParams](./mtrdeviceenergymanagementclusterpoweradjustrequestparams.md)
  The parameters of the Power Adjust Request command in the Device Energy Management cluster, which adjusts a device’s power for a duration.
- [class MTRDeviceEnergyManagementClusterPowerAdjustStartEvent](./mtrdeviceenergymanagementclusterpoweradjuststartevent.md)
- [class MTRDeviceEnergyManagementClusterPowerAdjustStruct](./mtrdeviceenergymanagementclusterpoweradjuststruct.md)
- [class MTRDeviceEnergyManagementClusterRequestConstraintBasedForecastParams](./mtrdeviceenergymanagementclusterrequestconstraintbasedforecastparams.md)
  The parameters of the Request Constraint Based Forecast command in the Device Energy Management cluster, which requests a new forecast.
- [class MTRDeviceEnergyManagementClusterResumeRequestParams](./mtrdeviceenergymanagementclusterresumerequestparams.md)
  The parameters of the Resume Request command in the Device Energy Management cluster, which ends a pause early.
- [class MTRDeviceEnergyManagementClusterResumedEvent](./mtrdeviceenergymanagementclusterresumedevent.md)
- [class MTRDeviceEnergyManagementClusterSlotAdjustmentStruct](./mtrdeviceenergymanagementclusterslotadjustmentstruct.md)
- [class MTRDeviceEnergyManagementClusterSlotStruct](./mtrdeviceenergymanagementclusterslotstruct.md)
- [class MTRDeviceEnergyManagementClusterStartTimeAdjustRequestParams](./mtrdeviceenergymanagementclusterstarttimeadjustrequestparams.md)
  The parameters of the Start Time Adjust Request command in the Device Energy Management cluster, which changes when a forecast starts.
- [class MTRDeviceEnergyManagementModeClusterChangeToModeParams](./mtrdeviceenergymanagementmodeclusterchangetomodeparams.md)
  The parameters of the Change To Mode command in the Device Energy Management Mode cluster, which changes the device’s mode.
- [class MTRDeviceEnergyManagementModeClusterChangeToModeResponseParams](./mtrdeviceenergymanagementmodeclusterchangetomoderesponseparams.md)
  The response that the Change To Mode command in the Device Energy Management Mode cluster returns, with a status and optional text.
- [class MTRDeviceEnergyManagementModeClusterModeOptionStruct](./mtrdeviceenergymanagementmodeclustermodeoptionstruct.md)
- [class MTRDeviceEnergyManagementModeClusterModeTagStruct](./mtrdeviceenergymanagementmodeclustermodetagstruct.md)
- [class MTRDeviceType](./mtrdevicetype.md)
  Meta-data about a device type defined in the Matter specification.
- [class MTRDishwasherAlarmClusterModifyEnabledAlarmsParams](./mtrdishwasheralarmclustermodifyenabledalarmsparams.md)
  The parameters of the Modify Enabled Alarms command in the Dishwasher Alarm cluster, which enables or suppresses alarms.
- [class MTRDishwasherAlarmClusterNotifyEvent](./mtrdishwasheralarmclusternotifyevent.md)
- [class MTRDishwasherAlarmClusterResetParams](./mtrdishwasheralarmclusterresetparams.md)
  The parameters of the Reset command in the Dishwasher Alarm cluster, which resets active and latched alarms.
- [class MTRDishwasherModeClusterChangeToModeParams](./mtrdishwashermodeclusterchangetomodeparams.md)
  The parameters of the Change To Mode command in the Dishwasher Mode cluster, which changes the dishwasher’s mode.
- [class MTRDishwasherModeClusterChangeToModeResponseParams](./mtrdishwashermodeclusterchangetomoderesponseparams.md)
  The response that the Change To Mode command in the Dishwasher Mode cluster returns, with a status and optional text.
- [class MTRDishwasherModeClusterModeOptionStruct](./mtrdishwashermodeclustermodeoptionstruct.md)
- [class MTRDishwasherModeClusterModeTagStruct](./mtrdishwashermodeclustermodetagstruct.md)
- [class MTRDoorLockClusterClearAliroReaderConfigParams](./mtrdoorlockclusterclearaliroreaderconfigparams.md)
  The parameters of the Clear Aliro Reader Config command in the Door Lock cluster, which clears the lock’s Aliro reader configuration.
- [class MTRDoorLockClusterSetAliroReaderConfigParams](./mtrdoorlockclustersetaliroreaderconfigparams.md)
  The parameters of the Set Aliro Reader Config command in the Door Lock cluster, which sends an Aliro reader configuration to the lock.
- [class MTRDoorLockClusterUnboltDoorParams](./mtrdoorlockclusterunboltdoorparams.md)
  The parameters of the Unbolt Door command in the Door Lock cluster, which unlocks the door without pulling the latch.
- [class MTRElectricalEnergyMeasurementClusterMeasurementAccuracyRangeStruct](./mtrelectricalenergymeasurementclustermeasurementaccuracyrangestruct.md)
- [class MTREndpointInfo](./mtrendpointinfo.md)
  Meta-data about an endpoint of a Matter node.
- [class MTREnergyEVSEClusterChargingTargetScheduleStruct](./mtrenergyevseclusterchargingtargetschedulestruct.md)
- [class MTREnergyEVSEClusterChargingTargetStruct](./mtrenergyevseclusterchargingtargetstruct.md)
- [class MTREnergyEVSEClusterClearTargetsParams](./mtrenergyevseclustercleartargetsparams.md)
  The parameters of the Clear Targets command in the Energy EVSE cluster, which clears all charging targets.
- [class MTREnergyEVSEClusterDisableParams](./mtrenergyevseclusterdisableparams.md)
  The parameters of the Disable command in the Energy EVSE cluster, which disables charging and discharging.
- [class MTREnergyEVSEClusterEVConnectedEvent](./mtrenergyevseclusterevconnectedevent.md)
- [class MTREnergyEVSEClusterEVNotDetectedEvent](./mtrenergyevseclusterevnotdetectedevent.md)
- [class MTREnergyEVSEClusterEnableChargingParams](./mtrenergyevseclusterenablechargingparams.md)
  The parameters of the Enable Charging command in the Energy EVSE cluster, which enables charging.
- [class MTREnergyEVSEClusterEnergyTransferStartedEvent](./mtrenergyevseclusterenergytransferstartedevent.md)
- [class MTREnergyEVSEClusterEnergyTransferStoppedEvent](./mtrenergyevseclusterenergytransferstoppedevent.md)
- [class MTREnergyEVSEClusterFaultEvent](./mtrenergyevseclusterfaultevent.md)
- [class MTREnergyEVSEClusterGetTargetsParams](./mtrenergyevseclustergettargetsparams.md)
  The parameters of the Get Targets command in the Energy EVSE cluster, which retrieves the charging targets.
- [class MTREnergyEVSEClusterGetTargetsResponseParams](./mtrenergyevseclustergettargetsresponseparams.md)
  The response that the Get Targets command in the Energy EVSE cluster returns, with the charging targets.
- [class MTREnergyEVSEClusterRFIDEvent](./mtrenergyevseclusterrfidevent.md)
- [class MTREnergyEVSEClusterSetTargetsParams](./mtrenergyevseclustersettargetsparams.md)
  The parameters of the Set Targets command in the Energy EVSE cluster, which sets charging targets.
- [class MTREnergyEVSEClusterStartDiagnosticsParams](./mtrenergyevseclusterstartdiagnosticsparams.md)
  The parameters of the Start Diagnostics command in the Energy EVSE cluster, which starts self-diagnostics.
- [class MTREnergyEVSEModeClusterChangeToModeParams](./mtrenergyevsemodeclusterchangetomodeparams.md)
  The parameters of the Change To Mode command in the Energy EVSE Mode cluster, which changes the mode of electric vehicle supply equipment.
- [class MTREnergyEVSEModeClusterChangeToModeResponseParams](./mtrenergyevsemodeclusterchangetomoderesponseparams.md)
  The response that the Change To Mode command in the Energy EVSE Mode cluster returns, which carries a status and optional status text.
- [class MTREnergyEVSEModeClusterModeOptionStruct](./mtrenergyevsemodeclustermodeoptionstruct.md)
- [class MTREnergyEVSEModeClusterModeTagStruct](./mtrenergyevsemodeclustermodetagstruct.md)
- [class MTRGeneralDiagnosticsClusterPayloadTestRequestParams](./mtrgeneraldiagnosticsclusterpayloadtestrequestparams.md)
  The parameters of the Payload Test Request command in the General Diagnostics cluster, which requests a response with a variable-length payload.
- [class MTRGeneralDiagnosticsClusterPayloadTestResponseParams](./mtrgeneraldiagnosticsclusterpayloadtestresponseparams.md)
  The response that the Payload Test Request command in the General Diagnostics cluster returns, which carries a variable-length payload.
- [class MTRGeneralDiagnosticsClusterTimeSnapshotParams](./mtrgeneraldiagnosticsclustertimesnapshotparams.md)
  The parameters of the Time Snapshot command in the General Diagnostics cluster, which takes a snapshot of the system time and the epoch time.
- [class MTRGeneralDiagnosticsClusterTimeSnapshotResponseParams](./mtrgeneraldiagnosticsclustertimesnapshotresponseparams.md)
  The response that the Time Snapshot command in the General Diagnostics cluster returns, which carries the system time and the POSIX time.
- [class MTRICDManagementClusterMonitoringRegistrationStruct](./mtricdmanagementclustermonitoringregistrationstruct.md)
- [class MTRICDManagementClusterRegisterClientParams](./mtricdmanagementclusterregisterclientparams.md)
  The parameters of the Register Client command in the Intermittently Connected Device (ICD) Management cluster, which registers a client.
- [class MTRICDManagementClusterRegisterClientResponseParams](./mtricdmanagementclusterregisterclientresponseparams.md)
  The response that the Register Client command in the ICD Management cluster returns, which carries the ICD counter value.
- [class MTRICDManagementClusterStayActiveRequestParams](./mtricdmanagementclusterstayactiverequestparams.md)
  The parameters of the Stay Active Request command in the ICD Management cluster, which asks the device to stay in active mode longer.
- [class MTRICDManagementClusterStayActiveResponseParams](./mtricdmanagementclusterstayactiveresponseparams.md)
  The response that the Stay Active Request command in the ICD Management cluster returns, which carries the promised active duration.
- [class MTRICDManagementClusterUnregisterClientParams](./mtricdmanagementclusterunregisterclientparams.md)
  The parameters of the Unregister Client command in the ICD Management cluster, which unregisters a client from the device.
- [class MTRLaundryWasherModeClusterChangeToModeParams](./mtrlaundrywashermodeclusterchangetomodeparams.md)
  The parameters of the Change To Mode command in the Laundry Washer Mode cluster, which changes the current mode of a laundry washer.
- [class MTRLaundryWasherModeClusterChangeToModeResponseParams](./mtrlaundrywashermodeclusterchangetomoderesponseparams.md)
  The response that the Change To Mode command in the Laundry Washer Mode cluster returns, which carries a status and optional status text.
- [class MTRLaundryWasherModeClusterModeOptionStruct](./mtrlaundrywashermodeclustermodeoptionstruct.md)
- [class MTRLaundryWasherModeClusterModeTagStruct](./mtrlaundrywashermodeclustermodetagstruct.md)
- [class MTRMediaPlaybackClusterActivateAudioTrackParams](./mtrmediaplaybackclusteractivateaudiotrackparams.md)
  The parameters of the Activate Audio Track command in the Media Playback cluster, which sets the active audio track of the streaming media.
- [class MTRMediaPlaybackClusterActivateTextTrackParams](./mtrmediaplaybackclusteractivatetexttrackparams.md)
  The parameters of the Activate Text Track command in the Media Playback cluster, which sets the active text track of the streaming media.
- [class MTRMediaPlaybackClusterDeactivateTextTrackParams](./mtrmediaplaybackclusterdeactivatetexttrackparams.md)
  The parameters of the Deactivate Text Track command in the Media Playback cluster, which stops displaying the active text track.
- [class MTRMediaPlaybackClusterStateChangedEvent](./mtrmediaplaybackclusterstatechangedevent.md)
- [class MTRMessagesClusterCancelMessagesRequestParams](./mtrmessagesclustercancelmessagesrequestparams.md)
  The parameters of the Cancel Messages Request command in the Messages cluster, which cancels requests to present messages.
- [class MTRMessagesClusterMessageCompleteEvent](./mtrmessagesclustermessagecompleteevent.md)
- [class MTRMessagesClusterMessagePresentedEvent](./mtrmessagesclustermessagepresentedevent.md)
- [class MTRMessagesClusterMessageQueuedEvent](./mtrmessagesclustermessagequeuedevent.md)
- [class MTRMessagesClusterMessageResponseOptionStruct](./mtrmessagesclustermessageresponseoptionstruct.md)
- [class MTRMessagesClusterMessageStruct](./mtrmessagesclustermessagestruct.md)
- [class MTRMessagesClusterPresentMessagesRequestParams](./mtrmessagesclusterpresentmessagesrequestparams.md)
  The parameters of the Present Messages Request command in the Messages cluster, which requests that a device present a message.
- [class MTRMicrowaveOvenControlClusterAddMoreTimeParams](./mtrmicrowaveovencontrolclusteraddmoretimeparams.md)
  The parameters of the Add More Time command in the Microwave Oven Control cluster, which adds time to the current cooking time.
- [class MTRMicrowaveOvenControlClusterSetCookingParametersParams](./mtrmicrowaveovencontrolclustersetcookingparametersparams.md)
  The parameters of the Set Cooking Parameters command in the Microwave Oven Control cluster, which sets values such as the cook time and power.
- [class MTRMicrowaveOvenModeClusterModeOptionStruct](./mtrmicrowaveovenmodeclustermodeoptionstruct.md)
- [class MTRMicrowaveOvenModeClusterModeTagStruct](./mtrmicrowaveovenmodeclustermodetagstruct.md)
- [class MTROccupancySensingClusterHoldTimeLimitsStruct](./mtroccupancysensingclusterholdtimelimitsstruct.md)
- [class MTROccupancySensingClusterOccupancyChangedEvent](./mtroccupancysensingclusteroccupancychangedevent.md)
- [class MTROvenCavityOperationalStateClusterErrorStateStruct](./mtrovencavityoperationalstateclustererrorstatestruct.md)
- [class MTROvenCavityOperationalStateClusterOperationCompletionEvent](./mtrovencavityoperationalstateclusteroperationcompletionevent.md)
- [class MTROvenCavityOperationalStateClusterOperationalCommandResponseParams](./mtrovencavityoperationalstateclusteroperationalcommandresponseparams.md)
  The response that the Pause, Stop, Start, and Resume commands in the Oven Cavity Operational State cluster return, with the resulting error state.
- [class MTROvenCavityOperationalStateClusterOperationalErrorEvent](./mtrovencavityoperationalstateclusteroperationalerrorevent.md)
- [class MTROvenCavityOperationalStateClusterOperationalStateStruct](./mtrovencavityoperationalstateclusteroperationalstatestruct.md)
- [class MTROvenCavityOperationalStateClusterStartParams](./mtrovencavityoperationalstateclusterstartparams.md)
  The parameters of the Start command in the Oven Cavity Operational State cluster, which starts the oven’s operation.
- [class MTROvenCavityOperationalStateClusterStopParams](./mtrovencavityoperationalstateclusterstopparams.md)
  The parameters of the Stop command in the Oven Cavity Operational State cluster, which stops the oven’s operation.
- [class MTROvenModeClusterChangeToModeParams](./mtrovenmodeclusterchangetomodeparams.md)
  The parameters of the Change To Mode command in the Oven Mode cluster, which changes the oven’s mode.
- [class MTROvenModeClusterChangeToModeResponseParams](./mtrovenmodeclusterchangetomoderesponseparams.md)
  The response that the Change To Mode command in the Oven Mode cluster returns, with a status and optional status text.
- [class MTROvenModeClusterModeOptionStruct](./mtrovenmodeclustermodeoptionstruct.md)
- [class MTROvenModeClusterModeTagStruct](./mtrovenmodeclustermodetagstruct.md)
- [class MTRRVCOperationalStateClusterGoHomeParams](./mtrrvcoperationalstateclustergohomeparams.md)
  The parameters of the Go Home command in the Robotic Vacuum Cleaner (RVC) Operational State cluster, which seeks the charging dock.
- [class MTRRefrigeratorAlarmClusterNotifyEvent](./mtrrefrigeratoralarmclusternotifyevent.md)
- [class MTRRefrigeratorAndTemperatureControlledCabinetModeClusterChangeToModeParams](./mtrrefrigeratorandtemperaturecontrolledcabinetmodeclusterchangetomodeparams.md)
  The parameters of the Change To Mode command in the Refrigerator And Temperature Controlled Cabinet Mode cluster, which changes the device’s mode.
- [class MTRRefrigeratorAndTemperatureControlledCabinetModeClusterChangeToModeResponseParams](./mtrrefrigeratorandtemperaturecontrolledcabinetmodeclusterchangetomoderesponseparams.md)
  The response that the Change To Mode command in the Refrigerator And Temperature Controlled Cabinet Mode cluster returns, with a status.
- [class MTRRefrigeratorAndTemperatureControlledCabinetModeClusterModeOptionStruct](./mtrrefrigeratorandtemperaturecontrolledcabinetmodeclustermodeoptionstruct.md)
- [class MTRRefrigeratorAndTemperatureControlledCabinetModeClusterModeTagStruct](./mtrrefrigeratorandtemperaturecontrolledcabinetmodeclustermodetagstruct.md)
- [class MTRServiceAreaClusterAreaInfoStruct](./mtrserviceareaclusterareainfostruct.md)
- [class MTRServiceAreaClusterAreaStruct](./mtrserviceareaclusterareastruct.md)
- [class MTRServiceAreaClusterLandmarkInfoStruct](./mtrserviceareaclusterlandmarkinfostruct.md)
- [class MTRServiceAreaClusterMapStruct](./mtrserviceareaclustermapstruct.md)
- [class MTRServiceAreaClusterProgressStruct](./mtrserviceareaclusterprogressstruct.md)
- [class MTRServiceAreaClusterSelectAreasParams](./mtrserviceareaclusterselectareasparams.md)
  The parameters of the Select Areas command in the Service Area cluster, which selects the areas where a device operates.
- [class MTRServiceAreaClusterSelectAreasResponseParams](./mtrserviceareaclusterselectareasresponseparams.md)
  The response that the Select Areas command in the Service Area cluster returns, with a status and status text.
- [class MTRServiceAreaClusterSkipAreaParams](./mtrserviceareaclusterskipareaparams.md)
  The parameters of the Skip Area command in the Service Area cluster, which skips an area so the device can operate at other areas.
- [class MTRServiceAreaClusterSkipAreaResponseParams](./mtrserviceareaclusterskiparearesponseparams.md)
  The response that the Skip Area command in the Service Area cluster returns, with a status and status text.
- [class MTRTargetNavigatorClusterTargetUpdatedEvent](./mtrtargetnavigatorclustertargetupdatedevent.md)
- [class MTRTemperatureControlClusterSetTemperatureParams](./mtrtemperaturecontrolclustersettemperatureparams.md)
  The parameters of the Set Temperature command in the Temperature Control cluster, which sets a target temperature or temperature level.
- [class MTRThermostatClusterAtomicRequestParams](./mtrthermostatclusteratomicrequestparams.md)
  The parameters of the Atomic Request command in the Thermostat cluster, which begins, commits, or cancels an atomic write.
- [class MTRThermostatClusterAtomicResponseParams](./mtrthermostatclusteratomicresponseparams.md)
  The response that the Atomic Request command in the Thermostat cluster returns, which carries the status of an atomic write.
- [class MTRThermostatClusterPresetStruct](./mtrthermostatclusterpresetstruct.md)
- [class MTRThermostatClusterPresetTypeStruct](./mtrthermostatclusterpresettypestruct.md)
- [class MTRThermostatClusterScheduleStruct](./mtrthermostatclusterschedulestruct.md)
- [class MTRThermostatClusterScheduleTransitionStruct](./mtrthermostatclusterscheduletransitionstruct.md)
- [class MTRThermostatClusterScheduleTypeStruct](./mtrthermostatclusterscheduletypestruct.md)
- [class MTRThermostatClusterSetActivePresetRequestParams](./mtrthermostatclustersetactivepresetrequestparams.md)
  The parameters of the Set Active Preset Request command in the Thermostat cluster, which sets the active preset.
- [class MTRThermostatClusterSetActiveScheduleRequestParams](./mtrthermostatclustersetactiveschedulerequestparams.md)
  The parameters of the Set Active Schedule Request command in the Thermostat cluster, which sets the active schedule.
- [class MTRThreadBorderRouterManagementClusterDatasetResponseParams](./mtrthreadborderroutermanagementclusterdatasetresponseparams.md)
  The response to a dataset request in the Thread Border Router Management cluster, which carries the requested operational dataset.
- [class MTRThreadBorderRouterManagementClusterGetActiveDatasetRequestParams](./mtrthreadborderroutermanagementclustergetactivedatasetrequestparams.md)
  The parameters of the Get Active Dataset Request command in the Thread Border Router Management cluster, which requests the active dataset.
- [class MTRThreadBorderRouterManagementClusterGetPendingDatasetRequestParams](./mtrthreadborderroutermanagementclustergetpendingdatasetrequestparams.md)
  The parameters of the Get Pending Dataset Request command in the Thread Border Router Management cluster, which requests the pending dataset.
- [class MTRThreadBorderRouterManagementClusterSetActiveDatasetRequestParams](./mtrthreadborderroutermanagementclustersetactivedatasetrequestparams.md)
  The parameters of the Set Active Dataset Request command in the Thread Border Router Management cluster, which sets the active dataset.
- [class MTRThreadBorderRouterManagementClusterSetPendingDatasetRequestParams](./mtrthreadborderroutermanagementclustersetpendingdatasetrequestparams.md)
  The parameters of the Set Pending Dataset Request command in the Thread Border Router Management cluster, which sets the pending dataset.
- [class MTRThreadNetworkDirectoryClusterAddNetworkParams](./mtrthreadnetworkdirectoryclusteraddnetworkparams.md)
  The parameters of the Add Network command in the Thread Network Directory cluster, which adds a network with an operational dataset.
- [class MTRThreadNetworkDirectoryClusterGetOperationalDatasetParams](./mtrthreadnetworkdirectoryclustergetoperationaldatasetparams.md)
  The parameters of the Get Operational Dataset command in the Thread Network Directory cluster, which retrieves a network’s dataset.
- [class MTRThreadNetworkDirectoryClusterOperationalDatasetResponseParams](./mtrthreadnetworkdirectoryclusteroperationaldatasetresponseparams.md)
  The response that the Get Operational Dataset command in the Thread Network Directory cluster returns, which carries the dataset.
- [class MTRThreadNetworkDirectoryClusterRemoveNetworkParams](./mtrthreadnetworkdirectoryclusterremovenetworkparams.md)
  The parameters of the Remove Network command in the Thread Network Directory cluster, which removes a network from the directory.
- [class MTRThreadNetworkDirectoryClusterThreadNetworkStruct](./mtrthreadnetworkdirectoryclusterthreadnetworkstruct.md)
- [class MTRTimeSynchronizationClusterDSTStatusEvent](./mtrtimesynchronizationclusterdststatusevent.md)
- [class MTRTimeSynchronizationClusterDSTTableEmptyEvent](./mtrtimesynchronizationclusterdsttableemptyevent.md)
- [class MTRTimeSynchronizationClusterFabricScopedTrustedTimeSourceStruct](./mtrtimesynchronizationclusterfabricscopedtrustedtimesourcestruct.md)
- [class MTRTimeSynchronizationClusterMissingTrustedTimeSourceEvent](./mtrtimesynchronizationclustermissingtrustedtimesourceevent.md)
- [class MTRTimeSynchronizationClusterSetDSTOffsetParams](./mtrtimesynchronizationclustersetdstoffsetparams.md)
  The parameters of the Set DST Offset command in the Time Synchronization cluster, which sets the daylight saving time offsets.
- [class MTRTimeSynchronizationClusterSetDefaultNTPParams](./mtrtimesynchronizationclustersetdefaultntpparams.md)
  The parameters of the Set Default NTP command in the Time Synchronization cluster, which sets the default Network Time Protocol (NTP) server.
- [class MTRTimeSynchronizationClusterSetTimeZoneParams](./mtrtimesynchronizationclustersettimezoneparams.md)
  The parameters of the Set Time Zone command in the Time Synchronization cluster, which sets the node’s time zone list.
- [class MTRTimeSynchronizationClusterSetTimeZoneResponseParams](./mtrtimesynchronizationclustersettimezoneresponseparams.md)
  The response that the Set Time Zone command in the Time Synchronization cluster returns, which indicates whether the node needs a DST offset.
- [class MTRTimeSynchronizationClusterSetTrustedTimeSourceParams](./mtrtimesynchronizationclustersettrustedtimesourceparams.md)
  The parameters of the Set Trusted Time Source command in the Time Synchronization cluster, which sets the node’s trusted time source.
- [class MTRTimeSynchronizationClusterTimeFailureEvent](./mtrtimesynchronizationclustertimefailureevent.md)
- [class MTRTimeSynchronizationClusterTimeZoneStatusEvent](./mtrtimesynchronizationclustertimezonestatusevent.md)
- [class MTRTimeSynchronizationClusterTrustedTimeSourceStruct](./mtrtimesynchronizationclustertrustedtimesourcestruct.md)
- [class MTRWaterHeaterManagementClusterBoostEndedEvent](./mtrwaterheatermanagementclusterboostendedevent.md)
- [class MTRWaterHeaterManagementClusterBoostParams](./mtrwaterheatermanagementclusterboostparams.md)
  The parameters of the Boost command in the Water Heater Management cluster, which requests that the water heater enter a boost state.
- [class MTRWaterHeaterManagementClusterBoostStartedEvent](./mtrwaterheatermanagementclusterbooststartedevent.md)
- [class MTRWaterHeaterManagementClusterCancelBoostParams](./mtrwaterheatermanagementclustercancelboostparams.md)
  The parameters of the Cancel Boost command in the Water Heater Management cluster, which cancels an ongoing boost.
- [class MTRWaterHeaterManagementClusterWaterHeaterBoostInfoStruct](./mtrwaterheatermanagementclusterwaterheaterboostinfostruct.md)
- [class MTRWaterHeaterModeClusterChangeToModeParams](./mtrwaterheatermodeclusterchangetomodeparams.md)
  The parameters of the Change To Mode command in the Water Heater Mode cluster, which changes the device’s mode.
- [class MTRWaterHeaterModeClusterChangeToModeResponseParams](./mtrwaterheatermodeclusterchangetomoderesponseparams.md)
  The response that the Change To Mode command in the Water Heater Mode cluster returns, which carries a status and optional status text.
- [class MTRWaterHeaterModeClusterModeOptionStruct](./mtrwaterheatermodeclustermodeoptionstruct.md)
- [class MTRWaterHeaterModeClusterModeTagStruct](./mtrwaterheatermodeclustermodetagstruct.md)
- [class MTRWiFiNetworkManagementClusterNetworkPassphraseRequestParams](./mtrwifinetworkmanagementclusternetworkpassphraserequestparams.md)
  The parameters of the Network Passphrase Request command in the Wi-Fi Network Management cluster, which requests the network passphrase.
- [class MTRWiFiNetworkManagementClusterNetworkPassphraseResponseParams](./mtrwifinetworkmanagementclusternetworkpassphraseresponseparams.md)
  The response that the Network Passphrase Request command in the Wi-Fi Network Management cluster returns, which carries the passphrase.
- [class MTRXPCDeviceControllerParameters](./mtrxpcdevicecontrollerparameters.md)
### Protocols
- [protocol MTRCommissioningDelegate](./mtrcommissioningdelegate.md)
- [protocol MTRXPCClientProtocol](./mtrxpcclientprotocol.md)
- [protocol MTRXPCClientProtocol_MTRDevice](./mtrxpcclientprotocol_mtrdevice.md)
- [protocol MTRXPCClientProtocol_MTRDeviceController](./mtrxpcclientprotocol_mtrdevicecontroller.md)
- [protocol MTRXPCServerProtocol](./mtrxpcserverprotocol.md)
- [protocol MTRXPCServerProtocol_MTRDevice](./mtrxpcserverprotocol_mtrdevice.md)
- [protocol MTRXPCServerProtocol_MTRDeviceController](./mtrxpcserverprotocol_mtrdevicecontroller.md)
### Structures
- [struct MTRAccessControlFeature](./mtraccesscontrolfeature.md)
- [struct MTRBridgedDeviceBasicInformationFeature](./mtrbridgeddevicebasicinformationfeature.md)
- [struct MTRChannelRecordingFlagBitmap](./mtrchannelrecordingflagbitmap.md)
- [struct MTRColorControlColorCapabilitiesBitmap](./mtrcolorcontrolcolorcapabilitiesbitmap.md)
- [struct MTRColorControlOptionsBitmap](./mtrcolorcontroloptionsbitmap.md)
- [struct MTRColorControlUpdateFlagsBitmap](./mtrcolorcontrolupdateflagsbitmap.md)
- [struct MTRCommissionerControlSupportedDeviceCategoryBitmap](./mtrcommissionercontrolsupporteddevicecategorybitmap.md)
- [struct MTRDeviceEnergyManagementFeature](./mtrdeviceenergymanagementfeature.md)
- [struct MTRDishwasherAlarmAlarmBitmap](./mtrdishwasheralarmalarmbitmap.md)
- [struct MTRDishwasherAlarmFeature](./mtrdishwasheralarmfeature.md)
- [struct MTREnergyEVSEFeature](./mtrenergyevsefeature.md)
- [struct MTREnergyEVSETargetDayOfWeekBitmap](./mtrenergyevsetargetdayofweekbitmap.md)
- [struct MTRGeneralDiagnosticsFeature](./mtrgeneraldiagnosticsfeature.md)
- [struct MTRICDManagementFeature](./mtricdmanagementfeature.md)
- [struct MTRICDManagementUserActiveModeTriggerBitmap](./mtricdmanagementuseractivemodetriggerbitmap.md)
- [struct MTRLaundryWasherControlsFeature](./mtrlaundrywashercontrolsfeature.md)
- [struct MTRMessagesFeature](./mtrmessagesfeature.md)
- [struct MTRMessagesMessageControlBitmap](./mtrmessagesmessagecontrolbitmap.md)
- [struct MTRMicrowaveOvenControlFeature](./mtrmicrowaveovencontrolfeature.md)
- [struct MTRNetworkCommissioningThreadCapabilitiesBitmap](./mtrnetworkcommissioningthreadcapabilitiesbitmap.md)
- [struct MTROccupancySensingFeature](./mtroccupancysensingfeature.md)
- [struct MTRPowerTopologyFeature](./mtrpowertopologyfeature.md)
- [struct MTRRefrigeratorAlarmAlarmBitmap](./mtrrefrigeratoralarmalarmbitmap.md)
- [struct MTRServiceAreaFeature](./mtrserviceareafeature.md)
- [struct MTRTemperatureControlFeature](./mtrtemperaturecontrolfeature.md)
- [struct MTRThermostatACErrorCodeBitmap](./mtrthermostatacerrorcodebitmap.md)
- [struct MTRThermostatHVACSystemTypeBitmap](./mtrthermostathvacsystemtypebitmap.md)
- [struct MTRThermostatOccupancyBitmap](./mtrthermostatoccupancybitmap.md)
- [struct MTRThermostatPresetTypeFeaturesBitmap](./mtrthermostatpresettypefeaturesbitmap.md)
- [struct MTRThermostatProgrammingOperationModeBitmap](./mtrthermostatprogrammingoperationmodebitmap.md)
- [struct MTRThermostatRelayStateBitmap](./mtrthermostatrelaystatebitmap.md)
- [struct MTRThermostatRemoteSensingBitmap](./mtrthermostatremotesensingbitmap.md)
- [struct MTRThermostatScheduleTypeFeaturesBitmap](./mtrthermostatscheduletypefeaturesbitmap.md)
- [struct MTRThreadBorderRouterManagementFeature](./mtrthreadborderroutermanagementfeature.md)
- [struct MTRTimeSynchronizationFeature](./mtrtimesynchronizationfeature.md)
- [struct MTRWaterHeaterManagementFeature](./mtrwaterheatermanagementfeature.md)
- [struct MTRWaterHeaterManagementWaterHeaterHeatSourceBitmap](./mtrwaterheatermanagementwaterheaterheatsourcebitmap.md)
### Variables
- [let MTRCommissioningSessionTransportType: String](./mtrcommissioningsessiontransporttype.md)
- [let MTRDeviceControllerRegistrationControllerCompressedFabricIDKey: String](./mtrdevicecontrollerregistrationcontrollercompressedfabricidkey.md)
- [let MTRDeviceControllerRegistrationControllerContextKey: String](./mtrdevicecontrollerregistrationcontrollercontextkey.md)
- [let MTRDeviceControllerRegistrationControllerIsRunningKey: String](./mtrdevicecontrollerregistrationcontrollerisrunningkey.md)
- [let MTRDeviceControllerRegistrationControllerNodeIDKey: String](./mtrdevicecontrollerregistrationcontrollernodeidkey.md)
- [let MTRDeviceControllerRegistrationDeviceInternalStateKey: String](./mtrdevicecontrollerregistrationdeviceinternalstatekey.md)
- [let MTRDeviceControllerRegistrationInterestedPathAttributeIDKey: String](./mtrdevicecontrollerregistrationinterestedpathattributeidkey.md)
- [let MTRDeviceControllerRegistrationInterestedPathClusterIDKey: String](./mtrdevicecontrollerregistrationinterestedpathclusteridkey.md)
- [let MTRDeviceControllerRegistrationInterestedPathEndpointIDKey: String](./mtrdevicecontrollerregistrationinterestedpathendpointidkey.md)
- [let MTRDeviceControllerRegistrationInterestedPathEventIDKey: String](./mtrdevicecontrollerregistrationinterestedpatheventidkey.md)
- [let MTRDeviceControllerRegistrationInterestedPathsForAttributesKey: String](./mtrdevicecontrollerregistrationinterestedpathsforattributeskey.md)
  A node entry carries the union of its delegates’ interested paths, sorted, under MTRDeviceControllerRegistrationInterestedPathsForAttributesKey and MTRDeviceControllerRegistrationInterestedPathsForEventsKey. The attribute paths include those of pending attribute-value waiters, so a node with only waiters is listed too. A missing key means every path. Each element is an NSNumber endpoint ID, or a dictionary of NSNumbers holding MTRDeviceControllerRegistrationInterestedPathEndpointIDKey and MTRDeviceControllerRegistrationInterestedPathClusterIDKey, plus MTRDeviceControllerRegistrationInterestedPathAttributeIDKey for an attribute path or MTRDeviceControllerRegistrationInterestedPathEventIDKey for an event path.
- [let MTRDeviceControllerRegistrationInterestedPathsForEventsKey: String](./mtrdevicecontrollerregistrationinterestedpathsforeventskey.md)
- [let MTRDeviceControllerRegistrationNodeIDKey: String](./mtrdevicecontrollerregistrationnodeidkey.md)
- [let MTRDeviceControllerRegistrationNodeIDsKey: String](./mtrdevicecontrollerregistrationnodeidskey.md)
- [let MTRUnpoweredInitialPhase: String](./mtrunpoweredinitialphase.md)
### Functions
- [func MTREventNameForID(MTRClusterIDType, MTREventIDType) -> String!](./mtreventnameforid%28_,_%29.md)
  Resolve Matter event IDs into a descriptive string.
- [func MTRRequestCommandNameForID(MTRClusterIDType, MTRCommandIDType) -> String!](./mtrrequestcommandnameforid%28_,_%29.md)
  Resolve Matter request (client to server) command IDs into a descriptive string.
- [func MTRResponseCommandNameForID(MTRClusterIDType, MTRCommandIDType) -> String!](./mtrresponsecommandnameforid%28_,_%29.md)
  Resolve Matter response (server to client) command IDs into a descriptive string.
### Enumerations
- [enum MTRAccessControlAccessRestrictionType](./mtraccesscontrolaccessrestrictiontype.md)
- [enum MTRChannelType](./mtrchanneltype.md)
- [enum MTRColorControlDirection](./mtrcolorcontroldirection.md)
- [enum MTRColorControlDriftCompensation](./mtrcolorcontroldriftcompensation.md)
- [enum MTRColorControlEnhancedColorMode](./mtrcolorcontrolenhancedcolormode.md)
- [enum MTRColorControlMoveMode](./mtrcolorcontrolmovemode.md)
- [enum MTRColorControlStepMode](./mtrcolorcontrolstepmode.md)
- [enum MTRContentAppObserverStatus](./mtrcontentappobserverstatus.md)
- [enum MTRDataTypeAtomicRequestTypeEnum](./mtrdatatypeatomicrequesttypeenum.md)
- [enum MTRDataTypeLandmarkTag](./mtrdatatypelandmarktag.md)
- [enum MTRDataTypePositionTag](./mtrdatatypepositiontag.md)
- [enum MTRDataTypeRelativePositionTag](./mtrdatatyperelativepositiontag.md)
- [enum MTRDeviceEnergyManagementAdjustmentCause](./mtrdeviceenergymanagementadjustmentcause.md)
- [enum MTRDeviceEnergyManagementCause](./mtrdeviceenergymanagementcause.md)
- [enum MTRDeviceEnergyManagementCostType](./mtrdeviceenergymanagementcosttype.md)
- [enum MTRDeviceEnergyManagementESAState](./mtrdeviceenergymanagementesastate.md)
- [enum MTRDeviceEnergyManagementESAType](./mtrdeviceenergymanagementesatype.md)
- [enum MTRDeviceEnergyManagementForecastUpdateReason](./mtrdeviceenergymanagementforecastupdatereason.md)
- [enum MTRDeviceEnergyManagementModeModeTag](./mtrdeviceenergymanagementmodemodetag.md)
- [enum MTRDeviceEnergyManagementOptOutState](./mtrdeviceenergymanagementoptoutstate.md)
- [enum MTRDeviceEnergyManagementPowerAdjustReason](./mtrdeviceenergymanagementpoweradjustreason.md)
- [enum MTRDeviceTypeIDType](./mtrdevicetypeidtype.md)
- [enum MTRDishwasherModeModeTag](./mtrdishwashermodemodetag.md)
- [enum MTRElectricalEnergyMeasurementMeasurementType](./mtrelectricalenergymeasurementmeasurementtype.md)
- [enum MTREnergyEVSEEnergyTransferStoppedReason](./mtrenergyevseenergytransferstoppedreason.md)
- [enum MTREnergyEVSEFaultState](./mtrenergyevsefaultstate.md)
- [enum MTREnergyEVSEModeModeTag](./mtrenergyevsemodemodetag.md)
- [enum MTREnergyEVSEState](./mtrenergyevsestate.md)
- [enum MTREnergyEVSESupplyState](./mtrenergyevsesupplystate.md)
- [enum MTRICDManagementClientType](./mtricdmanagementclienttype.md)
- [enum MTRICDManagementOperatingMode](./mtricdmanagementoperatingmode.md)
- [enum MTRLaundryDryerControlsDrynessLevel](./mtrlaundrydryercontrolsdrynesslevel.md)
- [enum MTRLaundryWasherControlsNumberOfRinses](./mtrlaundrywashercontrolsnumberofrinses.md)
- [enum MTRLaundryWasherModeModeTag](./mtrlaundrywashermodemodetag.md)
- [enum MTRMediaPlaybackCharacteristic](./mtrmediaplaybackcharacteristic.md)
- [enum MTRMessagesFutureMessagePreference](./mtrmessagesfuturemessagepreference.md)
- [enum MTRMessagesMessagePriority](./mtrmessagesmessagepriority.md)
- [enum MTRMicrowaveOvenModeModeTag](./mtrmicrowaveovenmodemodetag.md)
- [enum MTROvenCavityOperationalStateErrorState](./mtrovencavityoperationalstateerrorstate.md)
- [enum MTROvenCavityOperationalStateOperationalState](./mtrovencavityoperationalstateoperationalstate.md)
- [enum MTROvenModeModeTag](./mtrovenmodemodetag.md)
- [enum MTRRefrigeratorAndTemperatureControlledCabinetModeModeTag](./mtrrefrigeratorandtemperaturecontrolledcabinetmodemodetag.md)
- [enum MTRServiceAreaOperationalStatus](./mtrserviceareaoperationalstatus.md)
- [enum MTRServiceAreaSelectAreasStatus](./mtrserviceareaselectareasstatus.md)
- [enum MTRServiceAreaSkipAreaStatus](./mtrserviceareaskipareastatus.md)
- [enum MTRThermostatACCapacityFormat](./mtrthermostataccapacityformat.md)
- [enum MTRThermostatACCompressorType](./mtrthermostataccompressortype.md)
- [enum MTRThermostatACLouverPosition](./mtrthermostataclouverposition.md)
- [enum MTRThermostatACRefrigerantType](./mtrthermostatacrefrigeranttype.md)
- [enum MTRThermostatACType](./mtrthermostatactype.md)
- [enum MTRThermostatPresetScenario](./mtrthermostatpresetscenario.md)
- [enum MTRThermostatSetpointChangeSource](./mtrthermostatsetpointchangesource.md)
- [enum MTRThermostatStartOfWeek](./mtrthermostatstartofweek.md)
- [enum MTRThermostatTemperatureSetpointHold](./mtrthermostattemperaturesetpointhold.md)
- [enum MTRTimeSynchronizationStatusCode](./mtrtimesynchronizationstatuscode.md)
- [enum MTRTimeSynchronizationTimeZoneDatabase](./mtrtimesynchronizationtimezonedatabase.md)
- [enum MTRWaterHeaterManagementBoostState](./mtrwaterheatermanagementbooststate.md)
- [enum MTRWaterHeaterModeModeTag](./mtrwaterheatermodemodetag.md)
### Macros
- [MTRAppleAccessoryErrorsAppleAccessoryPersistentErrorCodeDeadboltJammed](./mtrappleaccessoryerrorsappleaccessorypersistenterrorcodedeadboltjammed.md)
- [MTRMaxErrorCode](./mtrmaxerrorcode.md)
- [MTR_AVAILABLE](./mtr_available.md)
- [MTR_DEPRECATED](./mtr_deprecated.md)
- [MTR_DEPRECATED_WITH_REPLACEMENT](./mtr_deprecated_with_replacement.md)
- [MTR_EXPORT](./mtr_export.md)
- [MTR_EXTERN](./mtr_extern.md)
- [MTR_NEWLY_AVAILABLE](./mtr_newly_available.md)
- [MTR_NEWLY_DEPRECATED](./mtr_newly_deprecated.md)
- [MTR_PROVISIONALLY_AVAILABLE](./mtr_provisionally_available.md)
- [MTR_SWIFT_DISFAVORED_OVERLOAD](./mtr_swift_disfavored_overload.md)
- [MTR_UNSTABLE_API](./mtr_unstable_api.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/Matter)*