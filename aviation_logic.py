from qgis.core import *
from qgis.gui import *

def _hms_from_s(seconds):
    # Handle potential null or negative IDs
    if seconds < 0:
        return "00:00:00"
        
    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    
    return f"{hours:02}:{minutes:02}:{seconds:02}"

@qgsfunction(args='auto', group='Aviation')
def hms(feature, parent):
    """
    Automatically takes the Feature ID, treats it as seconds,
    and returns an HH:MM:SS string.
    """
    # Get the ID of the current feature
    seconds = feature.id()
    return _hms_from_s(seconds)
    

@qgsfunction(args='auto', group='Aviation')
def true_attributes(attrs, feature, parent):
    """
    Returns a list of attribute names where the value is True.
    
    :param attrs: List of attribute names to check.
    :param feature: Current feature.
    :param parent: Parent context.
    :return: List of attribute names that are True.
    """
    return [attr for attr in attrs if feature[attr] == True]

FAILURE_FIELDS = ['DCU1AprFail', 'DCU1ECUFailL', 'DCU1ECUFailR', 'DCU2AprFail', 'DCU2ECUFailL', 
               'DCU2ECUFailR', 'PFD1InstrCompFail', 'PFD1XtlkFail', 'PFD2InstrCompFail', 'PFD2XtlkFail', 
               'LWingDuctFail', 'LPylonDuctFail', 'LManDuctFail', 'LFuseDuctFail', 'RWingDuctFail', 
               'RPylonDuctFail', 'RManDuctFail', 'RFuseDuctFail', 'WingAISnsrFail', 'LPitotBaseHeatFail', 
               'LPitotTubeHeatFail', 'RPitotBaseHeatFail', 'RPitotTubeHeatFail', 'StbyPitotHeatFail', 'LAOAHeatFail', 
               'RAOAHeatFail', 'TATHeatFail', 'LStaticHeatFail', 'RStaticHeatFail', 'AuxAOACaseHeatFail', 
               'AuxAOAHeatFail', 'IceDet1Fail', 'IceDet1Ice', 'IceDet2Fail', 'IceDet2Ice', 
               'NSCUFail', 'AskidInbdFail', 'AskidOutbdFail', 'MainBattChgrFail', 'APUBattChgrFail', 
               'LEngFireFail', 'LEngFire', 'LJpOvhtFail', 'LJpOvht', 'REngFireFail', 
               'REngFire', 'RJpOvhtFail', 'RJpOvht', 'APUFireFail', 'APUFire', 
               'MLGOvhtFail', 'MLGOvht', 'SPS1Fail', 'SPS1Stall', 'SPS1AltCompFail', 
               'SPS2Fail', 'SPS2Stall', 'SPS2AltCompFail', 'SPSPusherFail', 'FlapsFail', 'FSCU1AutoTailXferFail',
               'FSCU1TailPriXferFail', 'FSCU1TailSecXferFail', 'FSCU1TailXferSOVFail', 'FSCU2AutoTailXferFail', 
               'FSCU2TailPriXferFail', 'FSCU2TailSecXferFail', 'FSCU2TailXferSOVFail']

# fields = [
#     'ACEssTx', 'ACUtilBus1Ctcr', 'ACUtilBus1Volts', 'ACUtilBus2Ctcr', 'ACUtilBus2Volts', 'ADC1AltStdFt', 'ADC1IASKt', 'ADC1Mach', 'ADC1Overspeed', 'ADC1StallIASKt', 'ADC1TASKt', 'ADC1TAT_C', 'ADC1VSFpm', 'ADC2AltStdFt', 'ADC2IASKt', 
#     'ADC2Mach', 'ADC2Overspeed', 'ADC2StallIASKt', 'ADC2TASKt', 'ADC2TAT_C', 'ADC2VSFpm', 'ADGFreq', 'ADGVolts', 'AOADeg', 'APEPC', 'APUAdpOilTempHi', 'APUAdpOilTempLo', 'APUBattChgrFail', 'APUBattPower', 'APUBattVolts', 
#     'APUBtlLoPress', 'APUEgtC', 'APUFire', 'APUFireFail', 'APUFirePBAIn', 'APUFuelFlowLbsHr', 'APUFuelNegGValveClosed', 'APUFuelNegGValveOpen', 'APUFuelPressLo', 'APUFuelValveClosed', 'APUFuelValveOpen', 'APULCVOpen', 'APUOilPressLo', 'APUOilTempOK', 'APUPwrFuelPBAIn', 
#     'APUReady', 'APURpmPct', 'APUStarterRunning', 'ATSEng', 'Adf1FreqKHz', 'Adf1RelBrgDeg', 'Adf2FreqKHz', 'Adf2RelBrgDeg', 'AftEqptDoorClosed', 'AilTrimDeg', 'AskidInbdFail', 'AskidOutbdFail', 'AuxAOACaseHeatFail', 'AuxAOAHeatFail', 'BattBusVolts', 
#     'Bleed10thLPressPsi', 'Bleed10thLSOVClosed', 'Bleed10thRIsolOpen', 'Bleed10thRSOVClosed', 'Bleed14thIsolClosed', 'Bleed14thLSOVClosed', 'Bleed14thRSOVClosed', 'Btl1LoPress', 'Btl2LoPress', 'BulkFuelTemp', 'CPCManMode', 'CVRSyncWord', 'CabAltFt', 'CabDiffPsi', 'CabRateFpm', 
#     'CargoDoorClosed', 'CargoDoorLocked', 'CargoSmoke', 'CopilotApDisc', 'CopilotLBrakeOn', 'CopilotPitchDeg', 'CopilotPitchTrqNm', 'CopilotPtt', 'CopilotRBrakeOn', 'CopilotRollDeg', 'CopilotRollTrqNm', 'CopilotYawTrqNm', 'DCBus1Volts', 'DCBus2Volts', 'DCEmerBusVolts', 
#     'DCEssBusVolts', 'DCTie1', 'DCTie2', 'DCTie3', 'DCU1AprActL', 'DCU1AprActR', 'DCU1AprArmed', 'DCU1AprCmdOut', 'DCU1AprFail', 'DCU1AprTrigL', 'DCU1AprTrigR', 'DCU1AuralEnable', 'DCU1ECUFailL', 'DCU1ECUFailR', 'DCU2AprActL', 
#     'DCU2AprActR', 'DCU2AprArmed', 'DCU2AprCmdOut', 'DCU2AprFail', 'DCU2AprTrigL', 'DCU2AprTrigR', 'DCU2AuralEnable', 'DCU2ECUFailL', 'DCU2ECUFailR', 'DCUtilBus1Volts', 'DCUtilBus2Volts', 'Dme1DistNM', 'Dme1FreqMHz', 'Dme2DistNM', 'Dme2FreqMHz', 
#     'EFIS1BaroInhg', 'EFIS1MapRng', 'EFIS1TrueHdgOn', 'EFIS2BaroInhg', 'EFIS2MapRng', 'EFIS2TrueHdgOn', 'EmerLtsOff', 'EmerLtsOn', 'EmergACTx', 'Eng1FFLbsHr', 'Eng1FuelLoPress', 'Eng1FuelTempC', 'Eng1IgnA', 'Eng1IgnB', 'Eng1IttC', 
#     'Eng1N1', 'Eng1N1Vib', 'Eng1N2', 'Eng1N2VibHi', 'Eng1OilPressPsi', 'Eng1OilTempC', 'Eng1Start', 'Eng1ThrRevArmed', 'Eng1ThrRevDeployCmd', 'Eng1ThrRevDeployed', 'Eng1ThrRevUnlkd', 'Eng2FFLbsHr', 'Eng2FuelLoPress', 'Eng2FuelTempC', 'Eng2IgnA', 
#     'Eng2IgnB', 'Eng2IttC', 'Eng2N1', 'Eng2N1Vib', 'Eng2N2', 'Eng2N2VibHi', 'Eng2OilPressPsi', 'Eng2OilTempC', 'Eng2Start', 'Eng2ThrRevArmed', 'Eng2ThrRevDeployCmd', 'Eng2ThrRevDeployed', 'Eng2ThrRevUnlkd', 'EssTRU1Power', 'EssTRU1Volts', 
#     'EssTRU2Power', 'EssTRU2Volts', 'ExtACDoorClosed', 'ExtDCDoorClosed', 'FCC1APOn', 'FCC1AltSelFt', 'FCC1CrsSelDeg', 'FCC1FDOn', 'FCC1FDPtchDeg', 'FCC1FDRollDeg', 'FCC1FMSSpdCtrl', 'FCC1HdgSelDeg', 'FCC1IASSelKt', 'FCC1LatModeAct', 'FCC1LatModeArm', 
#     'FCC1MachSel', 'FCC1Msgs', 'FCC1NavSrcAct', 'FCC1Prim', 'FCC1SpdRefMach', 'FCC1Submodes', 'FCC1VertModeAct', 'FCC1VertModeArm', 'FCC1VsSelFpm', 'FCC1YDEng', 'FCC2APOn', 'FCC2AltSelFt', 'FCC2CrsSelDeg', 'FCC2FDOn', 'FCC2FDPtchDeg', 
#     'FCC2FDRollDeg', 'FCC2FMSSpdCtrl', 'FCC2HdgSelDeg', 'FCC2IASSelKt', 'FCC2LatModeAct', 'FCC2LatModeArm', 'FCC2MachSel', 'FCC2Msgs', 'FCC2NavSrcAct', 'FCC2Prim', 'FCC2SpdRefMach', 'FCC2Submodes', 'FCC2VertModeAct', 'FCC2VertModeArm', 'FCC2VsSelFpm', 
#     'FCC2YDEng', 'FDREvent', 'FMC1AltFt', 'FMC1DtgNm', 'FMC1DtkDegT', 'FMC1LatDeg', 'FMC1LonDeg', 'FMC1TkeDeg', 'FMC1VdevFt', 'FMC1XtkNm', 'FMC2AltFt', 'FMC2DtgNm', 'FMC2DtkDegT', 'FMC2LatDeg', 'FMC2LonDeg', 
#     'FMC2TkeDeg', 'FMC2VdevFt', 'FMC2XtkNm', 'FSCU1AutoTailXferFail', 'FSCU1AutoTailXferInh', 'FSCU1AuxLbs', 'FSCU1FuelQtyAccurLow', 'FSCU1LMainLbs', 'FSCU1RMainLbs', 'FSCU1TailLbs', 'FSCU1TailPriXferFail', 'FSCU1TailPriXferOn', 'FSCU1TailRflSOVOpen', 'FSCU1TailSecXferFail', 'FSCU1TailSecXferOn', 
#     'FSCU1TailXferMan', 'FSCU1TailXferSOVClosed', 'FSCU1TailXferSOVFail', 'FSCU1TailXferSOVOpen', 'FSCU2AutoTailXferFail', 'FSCU2AutoTailXferInh', 'FSCU2AuxLbs', 'FSCU2FuelQtyAccurLow', 'FSCU2LMainLbs', 'FSCU2RMainLbs', 'FSCU2TailLbs', 'FSCU2TailPriXferFail', 'FSCU2TailPriXferOn', 'FSCU2TailRflSOVOpen', 'FSCU2TailSecXferFail', 
#     'FSCU2TailSecXferOn', 'FSCU2TailXferMan', 'FSCU2TailXferSOVClosed', 'FSCU2TailXferSOVFail', 'FSCU2TailXferSOVOpen', 'FlapsAngle', 'FlapsFail', 'FlapsMotor1OK', 'FlapsMotor2OK', 'FuelDumpPBAIn', 'FuelDumpSOVClosed', 'FuelDumpSOVOpen', 'FuelGravXflowClosed', 'GCU1Amps', 'GCU1AutoXFFail', 
#     'GCU1AutoXFOff', 'GCU1FreqHz', 'GCU1Off', 'GCU1Ovld', 'GCU1Volts', 'GCU2Amps', 'GCU2AutoXFFail', 'GCU2AutoXFOff', 'GCU2FreqHz', 'GCU2Off', 'GCU2Ovld', 'GCU2Volts', 'GCU3Amps', 'GCU3FreqHz', 'GCU3Off', 
#     'GCU3Ovld', 'GCU3Volts', 'GLC1', 'GLC2', 'GPS1GSKt', 'GPS1HgtFt', 'GPS1LatDeg', 'GPS1LonDeg', 'GPS1NrSats', 'GPS1SBASProv', 'GPS1TrkDegT', 'GPS1VSFpm', 'GPS2GSKt', 'GPS2HgtFt', 'GPS2LatDeg', 
#     'GPS2LonDeg', 'GPS2NrSats', 'GPS2SBASProv', 'GPS2TrkDegT', 'GPS2VSFpm', 'GPWSStatus', 'GTC1', 'GTC2', 'GearSelDn', 'Hyd1ALoPress', 'Hyd1LvlRel', 'Hyd1PressPsi', 'Hyd1TempC', 'Hyd2ALoPress', 'Hyd2BLoPress', 
#     'Hyd2BPmpSel', 'Hyd2LvlRel', 'Hyd2PressPsi', 'Hyd2TempC', 'Hyd3ALoPress', 'Hyd3APmpSel', 'Hyd3BLoPress', 'Hyd3BPmpSel', 'Hyd3LvlRel', 'Hyd3PressPsi', 'Hyd3TempC', 'IRS1AltStdFt', 'IRS1BodyPtchRateDegPs', 'IRS1BodyRollRateDegPs', 'IRS1BodyYawRateDegPs', 
#     'IRS1FPADeg', 'IRS1GSKt', 'IRS1HdgDegT', 'IRS1LatAccMpss', 'IRS1LatDeg', 'IRS1LonDeg', 'IRS1LongAccMpss', 'IRS1MagVarDeg', 'IRS1NrmlAccMpss', 'IRS1PitchDeg', 'IRS1RollDeg', 'IRS1TimeInNavMin', 'IRS1TrkDegT', 'IRS1VSFpm', 'IRS2AltStdFt', 
#     'IRS2BodyPtchRateDegPs', 'IRS2BodyRollRateDegPs', 'IRS2BodyYawRateDegPs', 'IRS2FPADeg', 'IRS2GSKt', 'IRS2HdgDegT', 'IRS2LatAccMpss', 'IRS2LatDeg', 'IRS2LonDeg', 'IRS2LongAccMpss', 'IRS2MagVarDeg', 'IRS2NrmlAccMpss', 'IRS2PitchDeg', 'IRS2RollDeg', 'IRS2TimeInNavMin', 
#     'IRS2TrkDegT', 'IRS2VSFpm', 'IceDet1Fail', 'IceDet1Ice', 'IceDet2Fail', 'IceDet2Ice', 'InbdBrakePress', 'LAOAHeatFail', 'LAilDeg', 'LAilPCU1Jam', 'LAilPCU3Jam', 'LCowlAILoPress', 'LCowlAIOn', 'LElevDeg', 'LEngFire', 
#     'LEngFireFail', 'LFireSOVClosed', 'LFireSOVOpen', 'LFltSplrDeg', 'LFuelFiltImpBypass', 'LFuelPmpInop', 'LFuelPmpOn', 'LFuelXflowClosed', 'LFuseDuctFail', 'LGndSplrDeploy', 'LHFirePBAIn', 'LHydSOVOpen', 'LInbdBrkActPressPsi', 'LJpOvht', 'LJpOvhtFail', 
#     'LMainEjLoPress', 'LMainGearDnlk', 'LMainGearUplk', 'LManDuctFail', 'LOutbdBrkActPressPsi', 'LPackOff', 'LPitotBaseHeatFail', 'LPitotTubeHeatFail', 'LPylonDuctFail', 'LScavEjLoPress', 'LStaticHeatFail', 'LWindHeatOn', 'LWingAILoPress', 'LWingAIOvht', 'LWingAISuffHeat', 
#     'LWingDuctFail', 'LWshldHeatOn', 'MFD1LwrFrmt', 'MFD1UprFrmt', 'MFD2LwrFrmt', 'MFD2UprFrmt', 'MLGOvht', 'MLGOvhtFail', 'MainBattChgrFail', 'MainBattPower', 'MainBattVolts', 'MainDoorClosed', 'MainDoorInnHndlStowed', 'MainDoorLocked', 'MainDoorOutHndlStowed', 
#     'NSCUFail', 'Nav1FreqMHz', 'Nav1GsDDM', 'Nav1LocDDM', 'Nav1MkrFlags', 'Nav1RadialDeg', 'Nav2FreqMHz', 'Nav2GsDDM', 'Nav2LocDDM', 'Nav2MkrFlags', 'Nav2RadialDeg', 'NoseDoorClosed', 'NoseGearDnlk', 'NoseGearUplk', 'OutbdBrakePress', 
#     'OxyLoPress', 'OxyTankPressPsi', 'OxyTheraOn', 'OxygenSvcDoorClosed', 'PFD1BaroUnitsInhgOn', 'PFD1FLAlertSet', 'PFD1FPVOn', 'PFD1InstrCompFail', 'PFD1InstrMiscomp', 'PFD1LwrFrmt', 'PFD1MinBaroSet', 'PFD1MinRASet', 'PFD1MtrAltOn', 'PFD1SVSOn', 'PFD1XptrFD', 
#     'PFD1XtlkFail', 'PFD2BaroUnitsInhgOn', 'PFD2FLAlertSet', 'PFD2FPVOn', 'PFD2InstrCompFail', 'PFD2InstrMiscomp', 'PFD2LwrFrmt', 'PFD2MinBaroSet', 'PFD2MinRASet', 'PFD2MtrAltOn', 'PFD2SVSOn', 'PFD2XptrFD', 'PFD2XtlkFail', 'ParkBrakeSet', 'PaxOxygenOn', 
#     'PilotApDisc', 'PilotLBrakeOn', 'PilotPitchDeg', 'PilotPitchTrqNm', 'PilotPtt', 'PilotRBrakeOn', 'PilotRollDeg', 'PilotRollTrqNm', 'PilotYawTrqNm', 'PitchDisc', 'RA1HgtFt', 'RA2HgtFt', 'RAOAHeatFail', 'RAilDeg', 'RAilPCU2Jam', 
#     'RAilPCU3Jam', 'RElevDeg', 'REngFire', 'REngFireFail', 'RFireSOVClosed', 'RFireSOVOpen', 'RFltSplrDeg', 'RFuelFiltImpBypass', 'RFuelPmpInop', 'RFuelPmpOn', 'RFuelXflowClosed', 'RFuseDuctFail', 'RGndSplrDeploy', 'RHFirePBAIn', 'RHydSOVOpen', 
#     'RInbdBrkActPressPsi', 'RJpOvht', 'RJpOvhtFail', 'RMainEjLoPress', 'RMainGearDnlk', 'RMainGearUplk', 'RManDuctFail', 'ROutbdBrkActPressPsi', 'RPackOff', 'RPitotBaseHeatFail', 'RPitotTubeHeatFail', 'RPylonDuctFail', 'RScavEjLoPress', 'RStaticHeatFail', 'RWindHeatOn', 
#     'RWingAILoPress', 'RWingAIOvht', 'RWingAISuffHeat', 'RWingDuctFail', 'RWshldHeatOn', 'RamAirOpen', 'RefuelCtlDoorClosed', 'RefuelSvcDoorClosed', 'RollDisc', 'RudDeg', 'RudTrimDeg', 'RudderCtrlDeg', 'SPS1AltCompFail', 'SPS1Fail', 'SPS1Stall', 
#     'SPS2AltCompFail', 'SPS2Fail', 'SPS2Stall', 'SPSPusherFail', 'StabPos1', 'StabPos2', 'StbyAltFt', 'StbyBaroInhg', 'StbyIASKt', 'StbyMach', 'StbyPitchDeg', 'StbyPitotHeatFail', 'StbyRollDeg', 'TATHeatFail', 'TCASAdv', 
#     'TCASAltAbs', 'TCASCross', 'TCASFilter', 'TCASMaxGreen', 'TCASMaxRedHi', 'TCASMaxRedLo', 'TCASMinGreen', 'TCASMinRedHi', 'TCASMinRedLo', 'TCASMode', 'TCASMsg', 'TCASRAType', 'TCASRaSense', 'TCASRev', 'TCASTfc', 
#     'TRU1Power', 'TRU1Volts', 'TRU2Power', 'TRU2Volts', 'ToiletSmoke', 'ToiletSvcDoorClosed', 'VHF1FreqMHz', 'VHF1Tx', 'VHF2FreqMHz', 'VHF2Tx', 'VHF3FreqMHz', 'VHF3Tx', 'WaterSvcDoorClosed', 'WeightOnWheels', 'WingAIOn', 
#     'WingAISnsrFail', 'Xpdr1ADCNr', 'Xpdr1Code', 'Xpdr1Ident', 'Xpdr1Mode', 'Xpdr2ADCNr', 'Xpdr2Code', 'Xpdr2Ident', 'Xpdr2Mode']

def _ias_disagree(feature, parent):
    iass = sorted([ int(feature[key]) for key in ['ADC1IASKt', 'ADC2IASKt', 'StbyIASKt']])
    return abs(iass[0] - iass[-1]) > 10

@qgsfunction(args='auto', group='Aviation')
def ias_disagree(feature, parent):
    return _ias_disagree(feature, parent)

def generate_ra_label(feature, parent):
    ra1 = int(feature['RA1HgtFt'])
    ra2 = int(feature['RA2HgtFt'])
    if ra1 > 2500 and ra2 > 2500:
        return ''
    if abs(ra1 - ra2) > 10:
        return f' <div style="color: #FFFF00;">RA1 {ra1} RA2 {ra2}</div>'
    else:
        return f' RA1 {ra1}'

def speed_label(feature, parent):
    wow = int(feature['WeightOnWheels'])
    # default alt src
    alt_label = f'Baro1 {int(feature['ADC1AltStdFt'])}'
    if wow == 1:
        irs1gs = int(feature['IRS1GSKt'])
        speed_label = f"GS {irs1gs}"
    else:
        adc1 = int(feature['ADC1IASKt'])
        
        if _ias_disagree(feature, parent):
            adc2 = int(feature['ADC2IASKt'])
            stby = int(feature['StbyIASKt'])
            speed_label = f'<div style="color: #FFFF00; font-family: monospace;">IAS1 {adc1} IAS2 {adc2} StbyIAS {stby}</div>'
            alt_label = f'<div>Baro1 {int(feature['ADC1AltStdFt'])} Baro2 {int(feature['ADC2AltStdFt'])} StbyAlt {int(feature['StbyAltFt'])} GPS1 {feature['GPS1HgtFt']}</div>'
        else:
            speed_label = f"IAS1 {adc1}"
    ra_label = generate_ra_label(feature, parent)
    return f'<div style="color: #FFFFFF; font-family: monospace;">{speed_label}  {alt_label}{ra_label}</div>'

@qgsfunction(args='auto', group='Aviation')
def generate_label(feature, parent):
    try:
        row_id = feature.id()
        time_str = _hms_from_s(row_id)
        line1 = f'<div style="color: #FFFFFF; font-family: monospace;">{time_str} id: {row_id}</div>'
        return f"{line1}{speed_label(feature, parent)}{decode_fcc_fma(feature, parent)}{generate_failure_label(feature, parent)}"
    except Exception as e:
        return f'<div style="color: red;">Label Error: {str(e)}</div>'

def generate_failure_label(feature, parent):
    wow = int(feature['WeightOnWheels']) == 1
    if not _fail(feature, parent) or wow:
        return ''
    failures = filter(lambda x: int(feature[x]) == 1, FAILURE_FIELDS)
    return f'<div style="color: red;">{" ".join(failures)}</div>'

def _fail(feature, parent):
    return any(int(feature[field]) == 1 for field in FAILURE_FIELDS)

@qgsfunction(args='auto', group='Aviation')
def fail(feature, parent):
    return _fail(feature, parent)

def decode_fcc_fma(feature, parent):
    """
    Decodes FCC FMA using the feature object to access all columns directly.
    """
    # Mapping for Lateral (0-6)
    lat_map = ["", "ROLL", "HDG", "LNV", "VLOC", "TO", "GA"]
    
    # Mapping for Vertical (0-11)
    vert_map = ["", "PTCH", "ALTS", "ALTV", "ALT", "VS", "FLC", "TO", "GA", "GS", "GP", "PATH"]

    # Bitwise mapping for Submodes
    sub_bits = {
        1 << 0: "NAV",
        1 << 1: "APPR",
        1 << 2: "GS ARM",
        1 << 3: "GP ARM",
        1 << 4: "1/2 BANK",
        1 << 5: "CAP",
        1 << 6: "OSPD",
        1 << 7: "TURB",
        1 << 8: "VNAV",
        1 << 9: "PATH ARM",
        1 << 10: "B/C",
        1 << 11: "DR",
        1 << 12: "VOR",
        1 << 13: "LOC",
        1 << 14: "NAV2NAV ARM"
    }

    try:
        fcc1prim = int(feature['FCC1Prim'])
        fcc2prim = int(feature['FCC2Prim'])
        if fcc1prim == 1:
            arrow = "⬅️"
            fcc = 1
        elif fcc2prim == 1:
            arrow = "➡️"
            fcc = 2
        else:
            arrow = "?"
            return "INVALID FCC PRIM STATUS"

        lat_act = int(feature[f'FCC{fcc}LatModeAct'])
        lat_arm = int(feature[f'FCC{fcc}LatModeArm'])
        vert_act = int(feature[f'FCC{fcc}VertModeAct'])
        vert_arm = int(feature[f'FCC{fcc}VertModeArm'])
        sub_val = int(feature[f'FCC{fcc}Submodes'])
        ap_val = int(feature[f'FCC{fcc}APOn'])
        fd_val = int(feature[f'FCC{fcc}FDOn'])
        alt_sel = int(feature[f'FCC{fcc}AltSelFt'])

        l_act_str = lat_map[lat_act] if 0 <= lat_act < len(lat_map) else "    "
        v_act_str = vert_map[vert_act] if 0 <= vert_act < len(vert_map) else "    "
        l_arm_str = lat_map[lat_arm] if 0 <= lat_arm < len(lat_map) else "    "
        v_arm_str = vert_map[vert_arm] if 0 <= vert_arm < len(vert_map) else "    "
        active_sub_list = [name for bit, name in sub_bits.items() if (sub_val & bit)]

        ap = "AP" if ap_val == 1 else "  "
        fd = "FD" if fd_val == 1 else "  "


        if "VNAV" in active_sub_list and v_act_str not in ["TO", "GA", ""]:
            v_act_str = f"V{v_act_str}"

        if "CAP" in active_sub_list:
            v_act_str = f"{v_act_str} CAP"

        if l_act_str == "VLOC":
            src, *_ = [x for x in active_sub_list if x in ["LOC", "VOR", "B/C"]]
            l_act_str = src

        if l_act_str in ["LNV", "LOC", "VOR", "B/C"]:
            l_act_str = f"{l_act_str}{1 if fcc1prim == 1 else 2}"

        if l_arm_str == "VLOC":
            if not "NAV2NAV ARM" in active_sub_list:
                src, *_ = [x for x in active_sub_list if x in ["LOC", "VOR", "B/C"]]
                l_arm_str = src
            # NOTE: DURING NAV2NAV, NO SUFFICIENT INFO IN FDR TO TELL WHICH VLOC IS ARMED UNTIL ACTIVE

        if l_arm_str in ["LNV", "VLOC", "LOC", "VOR", "B/C"]:
            l_arm_str = f"{l_arm_str}{1 if fcc1prim == 1 else 2}"

        v_armed_subs = [mode.split(" ")[0] for mode in active_sub_list if mode in ["GS ARM", "GP ARM", "PATH ARM"]]
        if v_armed_subs:
            v_arm_str = f'{v_arm_str} {" ".join(v_armed_subs)}'

        if "APPR" in active_sub_list:
            if l_act_str in ["HDG"] or "NAV2NAV ARM" in active_sub_list:
                l_arm_str = f"APPR {l_arm_str}"
            else:
                l_act_str = f"APPR {l_act_str}"

        # Format the sub-list (Active submodes usually Green in PFD)
        sub_str = " | ".join(active_sub_list)
        sub_style = 'color: #000000;'
        # Define the PFD colors
        c_act = "#00FF00"  # Green
        c_arm = "#FFFFFF"  # White
        
        style_base = (
            'display: block; '
            'font-family: monospace; '
            'white-space: pre;'           # Keeps your f-string spaces intact
        )

        half_bank = "1/2BNK" if "1/2 BANK" in active_sub_list else None
        if half_bank:
            line2 = f'<div style="{style_base} color: {c_act};"><div style="color: #FFFFFF">{half_bank:^6} </div>{l_act_str:>4} | {ap} | {v_act_str:<12}</div>'
        else:
            line2 = f'<div style="{style_base} color: {c_act};">{l_act_str:>11} | {ap} | {v_act_str:<12}</div>'

        line1 = f'<div style="{style_base} color: {c_arm}">Alt_sel{fcc}: {alt_sel}ft SUB: {sub_str}</div>'
        line3 = f'<div style="{style_base} color: {c_arm};">{l_arm_str:>11}   {arrow}   {v_arm_str:<12}</div>'

        return f'{line1}{line2}{line3}'

    except KeyError as e:
        return f"MISSING COLUMN: {str(e)}"
    except (ValueError, TypeError):
        return "DATA_ERR"

# import refresh logic

import importlib
from qgis.utils import iface
from qgis.PyQt.QtCore import QFileSystemWatcher
from qgis.core import QgsExpression
import importlib

def on_file_changed(path):
    try:
        import aviation_logic
        importlib.reload(aviation_logic)
        
        # Explicitly update the QGIS Function Registry
        # This forces the Labeling engine to use the NEW code
        QgsExpression.registerFunction(aviation_logic.decode_fcc_fma)
        
        # Full redraw
        iface.mapCanvas().refreshAllLayers()
        print(f"--- FMA HOT-RELOADED ---")
    except Exception as e:
        print(f"RELOAD ERROR: {e}")

def setup_watcher(project_dir):
    from qgis.PyQt.QtCore import QFileSystemWatcher
    import os

    # Clean up old watcher to avoid duplicates
    if hasattr(iface, 'fma_watcher'):
        try:
            iface.fma_watcher.directoryChanged.disconnect()
        except:
            pass
        del iface.fma_watcher

    # Monitor the FOLDER instead of the file
    iface.fma_watcher = QFileSystemWatcher([project_dir])
    
    def handle_change(path):
        import sys
        import os
        import importlib
        import inspect  # FIXED: Define inspect inside the function
        from qgis.utils import iface
        from qgis.core import QgsProject, QgsExpression
        
        try:
            # 1. Ensure the directory is still in sys.path
            project_dir = os.path.dirname(QgsProject.instance().fileName())
            if project_dir not in sys.path:
                sys.path.append(project_dir)

            # 2. Force Python to find the 'spec' again
            # This fixes the "spec not found" error during Neovim's atomic save
            if 'aviation_logic' in sys.modules:
                importlib.invalidate_caches()
                import aviation_logic
                importlib.reload(aviation_logic)
            else:
                import aviation_logic

            # 3. Dynamic Auto-Registration
            reloaded_funcs = []
            for name, obj in inspect.getmembers(aviation_logic):
                # Check if it's a function and has the QGIS decorator attribute
                if inspect.isfunction(obj) and hasattr(obj, '_qgsfunction'):
                    QgsExpression.registerFunction(obj)
                    reloaded_funcs.append(name)
            
            # 4. Success Feedback
            iface.mapCanvas().refreshAllLayers()
            print(f"--- FMA Hot-Reload Successful ---")
            print(f"Functions updated: {', '.join(reloaded_funcs)}")
            
        except (ModuleNotFoundError, ImportError) as e:
            # This usually happens if the file is momentarily 'missing' during the save
            print(f"Syncing file... (Retrying on next event)")
        except Exception as e:
            print(f"Auto-Reload Error: {e}")

    iface.fma_watcher.directoryChanged.connect(handle_change)
    print(f"SUCCESS: Now watching directory: {project_dir}")
