"""Generated from tools/endpoints.json (FusionSolar app 2611052204). Do not edit.

One method per HTTP endpoint of the app, grouped like the app's API interfaces.
The methods return the decoded JSON as the server sends it (or the raw response
for downloads). Most endpoints are untested; parameter names are those of the app.
Regenerate with tools/generate_endpoints.py.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any
from urllib.parse import quote

if TYPE_CHECKING:
    from .client import Client


def _add(query: list[tuple[str, Any]], key: str, value: Any) -> None:
    if value is None:
        return
    if isinstance(value, (list, tuple, set)):
        query.extend((key, v) for v in value)
    else:
        query.append((key, value))


def _extend(query: list[tuple[str, Any]], params: Any) -> None:
    if not params:
        return
    items = params.items() if isinstance(params, dict) else params
    for key, value in items:
        _add(query, key, value)


class AlarmEndpoints:
    """Endpoints of ``AlarmServiceApi``."""

    def __init__(self, client: Client):
        self._c = client

    def alarm_alarm_count(self, *, body: Any = None) -> Any:
        """POST /rest/dp/dmaas/edgedc/v1/alarm/alarm-count

        App: ``AlarmServiceApi.b`` → ``Observable<BaseResponse<NetecoAlarmCount>>``

        Body ``NetecoAlarmParam``: ``alarmName``, ``alarmSourceType``, ``clearState``, ``confirmState``, ``displayOss``, ``endTime``, ``fdn``, ``fdnType``, ``level``, ``pageCount``, ``pageNum``, ``requestType``, ``serialNo``, ``sortType``, ``sourceName``, ``startTime``
        """
        target = "/rest/dp/dmaas/edgedc/v1/alarm/alarm-count"
        return self._c.request("POST", target, params=None, json=body)

    def alarm_alarm_detail(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/dmaas/edgedc/v1/alarm/alarm-detail

        App: ``AlarmServiceApi.j`` → ``Observable<BaseResponse<NetecoAlarmResponse>>``
        """
        target = "/rest/dp/dmaas/edgedc/v1/alarm/alarm-detail"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def alarm_alarm_list(self, *, body: Any = None) -> Any:
        """POST /rest/dp/dmaas/edgedc/v1/alarm/alarm-list

        App: ``AlarmServiceApi.f`` → ``Observable<BaseResponse<Object>>``

        Body ``NetecoAlarmParam``: ``alarmName``, ``alarmSourceType``, ``clearState``, ``confirmState``, ``displayOss``, ``endTime``, ``fdn``, ``fdnType``, ``level``, ``pageCount``, ``pageNum``, ``requestType``, ``serialNo``, ``sortType``, ``sourceName``, ``startTime``
        """
        target = "/rest/dp/dmaas/edgedc/v1/alarm/alarm-list"
        return self._c.request("POST", target, params=None, json=body)

    def alarm_alarm_reasons(self, *, alarm_id: Any = None, alarm_group_id: Any = None, reason_id: Any = None) -> Any:
        """GET /rest/neteco/modelmgr/v1/alarm/alarm-reasons

        App: ``AlarmServiceApi.g`` → ``Observable<List<AlarmCauseInfo>>``
        """
        target = "/rest/neteco/modelmgr/v1/alarm/alarm-reasons"
        query: list[tuple[str, Any]] = []
        _add(query, "alarmId", alarm_id)
        _add(query, "alarmGroupId", alarm_group_id)
        _add(query, "reasonId", reason_id)
        return self._c.request("GET", target, params=query or None)

    def alarm_get_alarm_count(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v2/alarm/getAlarmCount

        App: ``AlarmServiceApi.k`` → ``Observable<BaseResponse<NetecoAlarmCount>>``

        Body ``NetecoAlarmParam``: ``alarmName``, ``alarmSourceType``, ``clearState``, ``confirmState``, ``displayOss``, ``endTime``, ``fdn``, ``fdnType``, ``level``, ``pageCount``, ``pageNum``, ``requestType``, ``serialNo``, ``sortType``, ``sourceName``, ``startTime``
        """
        target = "/rest/neteco/phoneapp/v2/alarm/getAlarmCount"
        return self._c.request("POST", target, params=None, json=body)

    def alarm_get_alarm_detail(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET rest/neteco/phoneapp/v2/alarm/getAlarmDetail

        App: ``AlarmServiceApi.d`` → ``Observable<BaseResponse<NetecoAlarmResponse>>``
        """
        target = "rest/neteco/phoneapp/v2/alarm/getAlarmDetail"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def alarm_get_alarm_list(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v2/alarm/getAlarmList

        App: ``AlarmServiceApi.h`` → ``Observable<BaseResponse<Object>>``

        Body ``NetecoAlarmParam``: ``alarmName``, ``alarmSourceType``, ``clearState``, ``confirmState``, ``displayOss``, ``endTime``, ``fdn``, ``fdnType``, ``level``, ``pageCount``, ``pageNum``, ``requestType``, ``serialNo``, ``sortType``, ``sourceName``, ``startTime``
        """
        target = "/rest/neteco/phoneapp/v2/alarm/getAlarmList"
        return self._c.request("POST", target, params=None, json=body)

    def alarm_history_alarm_list(self, *, body: Any = None) -> Any:
        """POST /rest/dp/dmaas/edgedc/v1/alarm/history-alarm-list

        App: ``AlarmServiceApi.a`` → ``Observable<BaseResponse<Object>>``

        Body ``NetecoAlarmParam``: ``alarmName``, ``alarmSourceType``, ``clearState``, ``confirmState``, ``displayOss``, ``endTime``, ``fdn``, ``fdnType``, ``level``, ``pageCount``, ``pageNum``, ``requestType``, ``serialNo``, ``sortType``, ``sourceName``, ``startTime``
        """
        target = "/rest/dp/dmaas/edgedc/v1/alarm/history-alarm-list"
        return self._c.request("POST", target, params=None, json=body)

    def common_commoner(self, *, query_string: Any = None) -> Any:
        """GET /rest/neteco/phoneapp/v2/common/commoner

        App: ``AlarmServiceApi.e`` → ``Observable<BaseResponse<AlarmSourceTypeBean>>``
        """
        target = "/rest/neteco/phoneapp/v2/common/commoner"
        query: list[tuple[str, Any]] = []
        _add(query, "queryString", query_string)
        return self._c.request("GET", target, params=query or None)

    def get_alarm_cfg_asp(self, *, type: Any = None, para: Any = None, form: dict[str, Any] | None = None) -> Any:
        """POST /get_alarm_cfg.asp

        App: ``AlarmServiceApi.e`` → ``Observable<String>``
        """
        target = "/get_alarm_cfg.asp"
        data: dict[str, Any] = dict(form or {})
        if type is not None:
            data["type"] = type
        if para is not None:
            data["para"] = para
        return self._c.request("POST", target, params=None, data=data or None)

    def get_history_info_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_history_info.asp

        App: ``AlarmServiceApi.c`` → ``Observable<String>``
        """
        target = "/get_history_info.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_monitor_info_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_monitor_info.asp

        App: ``AlarmServiceApi.b`` → ``Observable<String>``
        """
        target = "/get_monitor_info.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def global_alarm_operation_progress(self, *, job_id: Any = None) -> Any:
        """GET rest/neteco/phoneapp/v1/global/alarmOperationProgress

        App: ``AlarmServiceApi.c`` → ``Observable<BaseResponse<NetecoAlarmOperateResult>>``
        """
        target = "rest/neteco/phoneapp/v1/global/alarmOperationProgress"
        query: list[tuple[str, Any]] = []
        _add(query, "jobId", job_id)
        return self._c.request("GET", target, params=query or None)

    def global_set_current_alarm_status(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/phoneapp/v1/global/set-current-alarm-status

        App: ``AlarmServiceApi.i`` → ``Observable<BaseResponse<NetecoAlarmRequestOperateResult>>``
        """
        target = "/rest/neteco/phoneapp/v1/global/set-current-alarm-status"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def set_alarm_cfg_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /set_alarm_cfg.asp

        App: ``AlarmServiceApi.d`` → ``Observable<String>``
        """
        target = "/set_alarm_cfg.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def set_monitor_info_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /set_monitor_info.asp

        App: ``AlarmServiceApi.a`` → ``Observable<String>``
        """
        target = "/set_monitor_info.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)


class AlarmServicePatchEndpoints:
    """Endpoints of ``AlarmServicePatchApi``."""

    def __init__(self, client: Client):
        self._c = client

    def alarm_app_alarm_details(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/phoneapp/v1/global/alarm/app-alarm-details

        App: ``AlarmServicePatchApi.c`` → ``Observable<BaseResponse<AlarmDetail>>``
        """
        target = "/rest/neteco/phoneapp/v1/global/alarm/app-alarm-details"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def alarm_app_alarm_list(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v1/global/alarm/app-alarm-list

        App: ``AlarmServicePatchApi.a`` → ``Observable<BaseResponse<Object>>``
        """
        target = "/rest/neteco/phoneapp/v1/global/alarm/app-alarm-list"
        return self._c.request("POST", target, params=None, json=body)

    def datacenter_query_alarm_detail(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/phoneapp/v1/datacenter/query-alarm-detail

        App: ``AlarmServicePatchApi.d`` → ``Observable<BaseResponse<AlarmDetail>>``
        """
        target = "/rest/neteco/phoneapp/v1/datacenter/query-alarm-detail"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def datacenter_query_alarm_list(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v1/datacenter/query-alarm-list

        App: ``AlarmServicePatchApi.b`` → ``Observable<BaseResponse<Object>>``
        """
        target = "/rest/neteco/phoneapp/v1/datacenter/query-alarm-list"
        return self._c.request("POST", target, params=None, json=body)


class AppEndpoints:
    """Endpoints of ``RequestApi``."""

    def __init__(self, client: Client):
        self._c = client

    def abort_use_item(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/privacy/v1/privacy/disagree

        App: ``RequestApi.abortUseItem`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/pvms/web/privacy/v1/privacy/disagree"
        return self._c.request("POST", target, params=None, json=body)

    def add_physics_view_page(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/station/v1/layout/sheet/add-sheet

        App: ``RequestApi.addPhysicsViewPage`` → ``Observable<BaseBeanBo<Long>>``

        Body ``AddPhysicViewListParam``: ``sheetName``, ``sheetNo``, ``stationDn``
        """
        target = "/rest/pvms/web/station/v1/layout/sheet/add-sheet"
        return self._c.request("POST", target, params=None, json=body)

    def add_station_roof(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/station/v1/layout/buildings

        App: ``RequestApi.addStationRoof`` → ``Observable<BuildingsHandleResult>``
        """
        target = "/rest/dp/pvms/station/v1/layout/buildings"
        return self._c.request("POST", target, params=None, json=body)

    def alarm_new_clear(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/fm/v1/operation-job

        App: ``RequestApi.alarmNewClear`` → ``Observable<BaseEntityBo<AlarmStatusSetBo>>``
        """
        target = "/rest/pvms/fm/v1/operation-job"
        return self._c.request("POST", target, params=None, json=body)

    def apply_admin_status(self, *, type: Any = None) -> Any:
        """GET /rest/dp/pvms/organization/v1/approval/role-change/apply-status

        App: ``RequestApi.applyAdminStatus`` → ``Observable<Map<String, Integer>>``
        """
        target = "/rest/dp/pvms/organization/v1/approval/role-change/apply-status"
        query: list[tuple[str, Any]] = []
        _add(query, "type", type)
        return self._c.request("GET", target, params=query or None)

    def apply_count(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/company/v1/selfregister/installer/apply

        App: ``RequestApi.applyCount`` → ``Observable<BaseBeanBo>``
        """
        target = "/rest/pvms/web/company/v1/selfregister/installer/apply"
        return self._c.request("POST", target, params=None, json=body)

    def auth_phone_or_email(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v1/authenticate/v1/getphoneverificationcode

        App: ``RequestApi.authPhoneOrEmail`` → ``Observable<BaseBeanBo<Object>>``

        Body ``GetUserPhoneVerifyCode``: ``code``, ``content``, ``duration``, ``identity``, ``method``, ``nationCode``, ``organizationId``, ``scene``, ``subject``, ``type``, ``userId``
        """
        target = "/rest/neteco/phoneapp/v1/authenticate/v1/getphoneverificationcode"
        return self._c.request("POST", target, params=None, json=body)

    def bind_device_to_user(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/imodbus/v1/opening-operation/bind-users

        App: ``RequestApi.bindDeviceToUser`` → ``Observable<BaseBeanBo<Boolean>>``
        """
        target = "/rest/neteco/web/imodbus/v1/opening-operation/bind-users"
        return self._c.request("POST", target, params=None, json=body)

    def bind_solar_account(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/netecoorganizationservice/v1/users/uniportal-bind

        App: ``RequestApi.bindSolarAccount`` → ``Observable<LoginBo>``
        """
        target = "/rest/dp/pvms/netecoorganizationservice/v1/users/uniportal-bind"
        return self._c.request("POST", target, params=None, json=body)

    def cancel_plant_authorized(self, *, body: Any = None) -> Any:
        """PUT /rest/dp/pvms/organization-website/v1/apply2authorization/cancel-task

        App: ``RequestApi.cancelPlantAuthorized`` → ``Observable<BaseBeanBo<AuthorizeAndCancelTaskResultBean>>``
        """
        target = "/rest/dp/pvms/organization-website/v1/apply2authorization/cancel-task"
        return self._c.request("PUT", target, params=None, json=body)

    def change_privilege(self, *, body: Any = None) -> Any:
        """PUT /rest/dp/pvms/web/nbi/v2/application-privilege

        App: ``RequestApi.changePrivilege`` → ``Observable<BaseBeanBo<CredentialBean>>``

        Body ``CredentialBean``: ``appId``, ``appKey``, ``hasCredential``, ``privilegeGroup``
        """
        target = "/rest/dp/pvms/web/nbi/v2/application-privilege"
        return self._c.request("PUT", target, params=None, json=body)

    def change_pwd(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/appauthen/v1/smapp/app/initializepassword

        App: ``RequestApi.changePwd`` → ``Observable<BaseEntityBo<ResetPassWordBean>>``
        """
        target = "/rest/neteco/appauthen/v1/smapp/app/initializepassword"
        return self._c.request("POST", target, params=None, json=body)

    def charging_gun_status(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/overview/charging-gun-status

        App: ``RequestApi.chargingGunStatus`` → ``Observable<ChargeHostGunStatusBo>``
        """
        target = "/rest/pvms/web/station/v1/overview/charging-gun-status"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def check_code_two_verify_step(self, *, tenant_zone_id: Any = None, body: Any = None) -> Any:
        """PUT /rest/dp/uidm/users/v1/user/accountcenter?updateType=twoFactorAuthenticationStatus&instanceId=smartpvms

        App: ``RequestApi.checkCodeTwoVerifyStep`` → ``Observable<BaseBeanBo<Void>>``
        """
        target = "/rest/dp/uidm/users/v1/user/accountcenter?updateType=twoFactorAuthenticationStatus&instanceId=smartpvms"
        query: list[tuple[str, Any]] = []
        _add(query, "tenantZoneId", tenant_zone_id)
        return self._c.request("PUT", target, params=query or None, json=body)

    def check_config_pass_word(self, *, body: Any = None) -> Any:
        """POST rest/pvms/web/management/v1/config/change_Pwd

        App: ``RequestApi.checkConfigPassWord`` → ``Observable<BaseEntityBo<Map<String, String>>>``
        """
        target = "rest/pvms/web/management/v1/config/change_Pwd"
        return self._c.request("POST", target, params=None, json=body)

    def check_duplication(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/organization/v2/userext/contact-duplication-check

        App: ``RequestApi.checkDuplication`` → ``Observable<Object>``

        Body ``CheckDuplicationParam``: ``type``, ``value``
        """
        target = "/rest/neteco/web/organization/v2/userext/contact-duplication-check"
        return self._c.request("POST", target, params=None, json=body)

    def check_email_is_exist(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/security/v1/usercontact

        App: ``RequestApi.checkEmailIsExist`` → ``Observable<BaseBeanBo<CheckExistResultBean>>``
        """
        target = "/rest/pvms/web/security/v1/usercontact"
        return self._c.request("POST", target, params=None, json=body)

    def check_email_name_consistency(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/netecoorganizationservice/v2/username-consistency

        App: ``RequestApi.checkEmailNameConsistency`` → ``Observable<UserNameConsistencyBean>``
        """
        target = "/rest/dp/pvms/netecoorganizationservice/v2/username-consistency"
        return self._c.request("POST", target, params=None, json=body)

    def check_invite_contact(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/organization/v2/users/check-contact-to-invite

        App: ``RequestApi.checkInviteContact`` → ``Observable<BaseResponse<Void>>``
        """
        target = "/rest/neteco/web/organization/v2/users/check-contact-to-invite"
        return self._c.request("POST", target, params=None, json=body)

    def check_migrate_plant(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/netecoorganizationservice/v2/migrate/owner/check

        App: ``RequestApi.checkMigratePlant`` → ``Observable<MigrateResultBean>``
        """
        target = "/rest/dp/pvms/netecoorganizationservice/v2/migrate/owner/check"
        return self._c.request("POST", target, params=None, json=body)

    def check_pass_word(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v1/authenticate/v1/checkuserpassword

        App: ``RequestApi.checkPassWord`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/neteco/phoneapp/v1/authenticate/v1/checkuserpassword"
        return self._c.request("POST", target, params=None, json=body)

    def check_pwd_weak(self, *, body: Any = None) -> Any:
        """PUT /rest/pvms/web/security/v1/checkpwdweak

        App: ``RequestApi.checkPwdWeak`` → ``Observable<Boolean>``
        """
        target = "/rest/pvms/web/security/v1/checkpwdweak"
        return self._c.request("PUT", target, params=None, json=body)

    def check_share_station(self, *, station_dn: Any = None) -> Any:
        """GET /rest/pvms/web/sharestation/v1/check-share-station

        App: ``RequestApi.checkShareStation`` → ``Observable<BaseBeanBo>``
        """
        target = "/rest/pvms/web/sharestation/v1/check-share-station"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDn", station_dn)
        return self._c.request("GET", target, params=query or None)

    def check_station_contact_valid(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/config/domain/v3/power-station/check-contactinfo

        App: ``RequestApi.checkStationContactValid`` → ``Observable<BaseEntityBo<String>>``
        """
        target = "/rest/neteco/web/config/domain/v3/power-station/check-contactinfo"
        return self._c.request("POST", target, params=None, json=body)

    def check_station_name(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/config/domain/v1/power-station/check-name

        App: ``RequestApi.checkStationName`` → ``Observable<Boolean>``
        """
        target = "/rest/neteco/web/config/domain/v1/power-station/check-name"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def check_station_permission(self, path: str, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/{path}/v1/processauthority

        App: ``RequestApi.checkStationPermission`` → ``Observable<BaseBeanBo>``

        Body ``CheckUserHaveStation``: ``dnlist``, ``processUserID``, ``userId``
        """
        target = "/rest/pvms/web/{path}/v1/processauthority"
        target = target.replace("{path}", quote(str(path), safe=""))
        return self._c.request("POST", target, params=None, json=body)

    def check_user_in_saas(self) -> Any:
        """GET /rest/dp/pvms/organization/v1/user/check/saas-status

        App: ``RequestApi.checkUserInSaas`` → ``Observable<VerifyContactBo>``
        """
        target = "/rest/dp/pvms/organization/v1/user/check/saas-status"
        return self._c.request("GET", target, params=None)

    def check_user_is_repeat(self, *, user_name: Any = None) -> Any:
        """GET /rest/neteco/web/organization/v2/userext/name-duplication-check

        App: ``RequestApi.checkUserIsRepeat`` → ``Observable<Boolean>``
        """
        target = "/rest/neteco/web/organization/v2/userext/name-duplication-check"
        query: list[tuple[str, Any]] = []
        _add(query, "userName", user_name)
        return self._c.request("GET", target, params=query or None)

    def check_verify_code(self, *, app_id: Any = None, instance_id: Any = None, zone_id: Any = None, body: Any = None) -> Any:
        """POST /rest/dp/uidm/auth/v2/check-verify-code

        App: ``RequestApi.checkVerifyCode`` → ``Observable<BaseBeanBo<CheckVerifyResponseBean>>``

        Body ``CheckContactVerifyCodeBo``: ``clientMode``, ``nationCode``, ``scene``, ``type``, ``userId``, ``verifyCode``
        """
        target = "/rest/dp/uidm/auth/v2/check-verify-code"
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        if instance_id is not None:
            hdrs["instance-id"] = str(instance_id)
        if zone_id is not None:
            hdrs["zone-id"] = str(zone_id)
        return self._c.request("POST", target, params=None, json=body, headers=hdrs or None)

    def clear_or_sure_alarm(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/phoneapp/v1/global/set-current-alarm-status

        App: ``RequestApi.clearOrSureAlarm`` → ``Observable<BaseEntityBo<AlarmStatusSetBo>>``
        """
        target = "/rest/neteco/phoneapp/v1/global/set-current-alarm-status"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def commit_new_alarm_defect(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/defect/v1

        App: ``RequestApi.commitNewAlarmDefect`` → ``Observable<BaseBeanBo<DefectInfoBean>>``

        Body ``DefectParams``: ``defectInfo``, ``process``
        """
        target = "/rest/pvms/web/defect/v1"
        return self._c.request("POST", target, params=None, json=body)

    def company_lookup(self, *, user_id: Any = None, p_: Any = None) -> Any:
        """GET /rest/neteco/web/organization/v2/userext/company-lookup

        App: ``RequestApi.companyLookup`` → ``Observable<BaseBeanBo<CompanyBo>>``
        """
        target = "/rest/neteco/web/organization/v2/userext/company-lookup"
        query: list[tuple[str, Any]] = []
        _add(query, "userId", user_id)
        _add(query, "_", p_)
        return self._c.request("GET", target, params=query or None)

    def complete_inspection_task(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/inspect/v1/complete

        App: ``RequestApi.completeInspectionTask`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/pvms/web/inspect/v1/complete"
        return self._c.request("POST", target, params=None, json=body)

    def config_plan(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/charger/plan/config-plan

        App: ``RequestApi.configPlan`` → ``Observable<db7<Void>>``

        Body ``ChargingPlanRequestBo``: ``accountId``, ``dnId``, ``plans``, ``switchOn``
        """
        target = "/rest/neteco/web/homemgr/v1/charger/plan/config-plan"
        return self._c.request("POST", target, params=None, json=body)

    def confirm_afc_alarm(self, *, station_dn: Any = None) -> Any:
        """GET /rest/pvms/web/alarm/v1/clear/afci

        App: ``RequestApi.confirmAfcAlarm`` → ``Observable<BaseBeanBo<String>>``
        """
        target = "/rest/pvms/web/alarm/v1/clear/afci"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDn", station_dn)
        return self._c.request("GET", target, params=query or None)

    def create_credential(self) -> Any:
        """POST /rest/dp/pvms/web/nbi/v2/application-credential

        App: ``RequestApi.createCredential`` → ``Observable<BaseBeanBo<CredentialBean>>``
        """
        target = "/rest/dp/pvms/web/nbi/v2/application-credential"
        return self._c.request("POST", target, params=None)

    def create_defect_task(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/defect/v1

        App: ``RequestApi.createDefectTask`` → ``Observable<BaseBeanBo<DefectInfoBean>>``

        Body ``DefectParams``: ``defectInfo``, ``process``
        """
        target = "/rest/pvms/web/defect/v1"
        return self._c.request("POST", target, params=None, json=body)

    def create_defect_update_task(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/imodbus/v1/upgrade-management/defect-upgrade-confirm

        App: ``RequestApi.createDefectUpdateTask`` → ``Observable<BaseEntityBo<Object>>``
        """
        target = "/rest/neteco/web/imodbus/v1/upgrade-management/defect-upgrade-confirm"
        return self._c.request("POST", target, params=None, json=body)

    def create_dn_tariff(self, dn: str, *, app_id: Any = None, body: Any = None) -> Any:
        """POST /rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/tariff

        App: ``RequestApi.createDnTariff`` → ``Observable<Long>``
        """
        target = "/rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/tariff"
        target = target.replace("{dn}", quote(str(dn), safe=""))
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("POST", target, params=None, json=body, headers=hdrs or None)

    def create_inspection_task(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/inspect/v1/task

        App: ``RequestApi.createInspectionTask`` → ``Observable<BaseBeanBo<BaseBeanBo<CreateInspectBo>>>``

        Body ``CreateInspectParam``: ``inspectObjList``, ``taskDesc``, ``taskName``
        """
        target = "/rest/pvms/web/inspect/v1/task"
        return self._c.request("POST", target, params=None, json=body)

    def create_live_data_subscribe(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/livedata/v1/subscribe

        App: ``RequestApi.createLiveDataSubscribe`` → ``Observable<LiveDataResultBo>``
        """
        target = "/rest/dp/pvms/livedata/v1/subscribe"
        return self._c.request("POST", target, params=None, json=body)

    def create_migrate_task(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/netecoorganizationservice/v2/migrate/owner/plant-task

        App: ``RequestApi.createMigrateTask`` → ``Observable<MigrateResultBean>``
        """
        target = "/rest/dp/pvms/netecoorganizationservice/v2/migrate/owner/plant-task"
        return self._c.request("POST", target, params=None, json=body)

    def create_role_change(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/organization/v1/approval/role-change/application

        App: ``RequestApi.createRoleChange`` → ``Observable<BaseResponse<Void>>``
        """
        target = "/rest/dp/pvms/organization/v1/approval/role-change/application"
        return self._c.request("POST", target, params=None, json=body)

    def create_station(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/config/domain/v1/power-station/create-bound-plant

        App: ``RequestApi.createStation`` → ``Observable<BaseEntityBo<CreateStationResBo>>``

        Body ``CreateStationArg``: ``neList``, ``station``, ``stationOwner``, ``priceConfigList``, ``isNotCreateGroundPlant``, ``isRegionQuery``
        """
        target = "/rest/neteco/web/config/domain/v1/power-station/create-bound-plant"
        return self._c.request("POST", target, params=None, json=body)

    def create_station_v2(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/config/domain/v2/power-station/create-bound-plant

        App: ``RequestApi.createStationV2`` → ``Observable<BaseEntityBo<CreateStationResBo>>``

        Body ``CreateStationArg``: ``neList``, ``station``, ``stationOwner``, ``priceConfigList``, ``isNotCreateGroundPlant``, ``isRegionQuery``
        """
        target = "/rest/neteco/web/config/domain/v2/power-station/create-bound-plant"
        return self._c.request("POST", target, params=None, json=body)

    def create_station_v3(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/config/domain/v3/power-station/create-bound-plant

        App: ``RequestApi.createStationV3`` → ``Observable<BaseEntityBo<CreateStationResBo>>``

        Body ``CreateStationArg``: ``neList``, ``station``, ``stationOwner``, ``priceConfigList``, ``isNotCreateGroundPlant``, ``isRegionQuery``
        """
        target = "/rest/neteco/web/config/domain/v3/power-station/create-bound-plant"
        return self._c.request("POST", target, params=None, json=body)

    def create_user(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/organization/v2/users

        App: ``RequestApi.createUser`` → ``Observable<BaseBeanBo<CreateUserResultBo>>``

        Body ``CreateUserParam``: ``avatarId``, ``boundCompanyList``, ``boundStationList``, ``company``, ``description``, ``email``, ``nationCode``, ``password``, ``phone``, ``role``, ``userId``, ``userName``
        """
        target = "/rest/neteco/web/organization/v2/users"
        return self._c.request("POST", target, params=None, json=body)

    def deal_plant_approval(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/organization/v2/migrate/plant-task/approval

        App: ``RequestApi.dealPlantApproval`` → ``Observable<BaseBeanBo<Object>>``

        Body ``DealTaskParams``: ``approvalTaskIdList``, ``comments``, ``isDeleteNbUser``, ``resultType``, ``type``
        """
        target = "/rest/neteco/web/organization/v2/migrate/plant-task/approval"
        return self._c.request("POST", target, params=None, json=body)

    def deal_plant_authorized(self, *, body: Any = None) -> Any:
        """PUT /rest/dp/pvms/organization-website/v1/apply2authorization/authorize-task

        App: ``RequestApi.dealPlantAuthorized`` → ``Observable<BaseBeanBo<AuthorizeAndCancelTaskResultBean>>``
        """
        target = "/rest/dp/pvms/organization-website/v1/apply2authorization/authorize-task"
        return self._c.request("PUT", target, params=None, json=body)

    def del_devices(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/device/v1/delete-device

        App: ``RequestApi.delDevices`` → ``Observable<DeviceDeletionResponseBo<BatchDeletionBo>>``

        Body ``DelParams``: ``careResetPwdResult``, ``dnIdList``, ``verCode``
        """
        target = "/rest/pvms/web/device/v1/delete-device"
        return self._c.request("POST", target, params=None, json=body)

    def delete_batch_list(self, *, care_reset_pwd_result: Any = None, body: Any = None) -> Any:
        """POST /rest/neteco/web/imodbus/v1/ne-service/ne/batch-deletion

        App: ``RequestApi.deleteBatchList`` → ``Observable<DeviceDeletionResponseBo<BatchDeletionBo>>``
        """
        target = "/rest/neteco/web/imodbus/v1/ne-service/ne/batch-deletion"
        query: list[tuple[str, Any]] = []
        _add(query, "careResetPwdResult", care_reset_pwd_result)
        return self._c.request("POST", target, params=query or None, json=body)

    def delete_credential(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """DELETE /rest/dp/pvms/web/nbi/v2/application-credential

        App: ``RequestApi.deleteCredential`` → ``Observable<BaseBeanBo<CredentialBean>>``
        """
        target = "/rest/dp/pvms/web/nbi/v2/application-credential"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("DELETE", target, params=query or None)

    def delete_file(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/defect/v1/deleteFile

        App: ``RequestApi.deleteFile`` → ``Observable<BaseBeanBo<String>>``

        Body ``DeleteFile``: ``fileId``, ``serviceId``, ``type``
        """
        target = "/rest/pvms/web/defect/v1/deleteFile"
        return self._c.request("POST", target, params=None, json=body)

    def delete_layout_sheet(self, *, body: Any = None) -> Any:
        """DELETE /rest/pvms/web/station/v1/layout/sheet/delete-sheet

        App: ``RequestApi.deleteLayoutSheet`` → ``Observable<BaseBeanBo<Void>>``
        """
        target = "/rest/pvms/web/station/v1/layout/sheet/delete-sheet"
        return self._c.request("DELETE", target, params=None, json=body)

    def delete_registration(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/organization/v2/users/deregistration

        App: ``RequestApi.deleteRegistration`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/neteco/web/organization/v2/users/deregistration"
        return self._c.request("POST", target, params=None, json=body)

    def delete_station_diagram(self, *, body: Any = None) -> Any:
        """DELETE /rest/pvms/web/station/v1/diagram

        App: ``RequestApi.deleteStationDiagram`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/pvms/web/station/v1/diagram"
        return self._c.request("DELETE", target, params=None, json=body)

    def delete_station_diagrams(self, *, body: Any = None) -> Any:
        """DELETE /rest/pvms/web/station/v1/diagram/delete-diagrams

        App: ``RequestApi.deleteStationDiagrams`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/pvms/web/station/v1/diagram/delete-diagrams"
        return self._c.request("DELETE", target, params=None, json=body)

    def delete_station_roof(self, *, body: Any = None) -> Any:
        """DELETE /rest/dp/pvms/station/v1/layout/buildings

        App: ``RequestApi.deleteStationRoof`` → ``Observable<BuildingsHandleResult>``
        """
        target = "/rest/dp/pvms/station/v1/layout/buildings"
        return self._c.request("DELETE", target, params=None, json=body)

    def detect_disconnect(self, *, station_dn: Any = None) -> Any:
        """GET /rest/pvms/web/station/v1/layout/disconnect-detect-menu

        App: ``RequestApi.detectDisconnect`` → ``Observable<BaseBeanBo<DetectDisconnectMenuBo>>``
        """
        target = "/rest/pvms/web/station/v1/layout/disconnect-detect-menu"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDn", station_dn)
        return self._c.request("GET", target, params=query or None)

    def device_opt_compare(self, *, dn: Any = None, esn: Any = None, is_ne: Any = None, body: Any = None) -> Any:
        """POST /rest/neteco/web/displacement/v1/device-compare

        App: ``RequestApi.deviceOptCompare`` → ``Observable<BaseEntityBo<Map<String, DevicePropertyBo.Entity>>>``
        """
        target = "/rest/neteco/web/displacement/v1/device-compare"
        query: list[tuple[str, Any]] = []
        _add(query, "dn", dn)
        _add(query, "esn", esn)
        _add(query, "isNe", is_ne)
        return self._c.request("POST", target, params=query or None, json=body)

    def device_replace(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/displacement/v1/device-replace

        App: ``RequestApi.deviceReplace`` → ``Observable<BaseEntityBo<Object>>``

        Body ``DeviceReplaceParam``: ``dn``, ``esn``, ``isNe``, ``signalIdList``
        """
        target = "/rest/neteco/web/displacement/v1/device-replace"
        return self._c.request("POST", target, params=None, json=body)

    def device_update_confirm(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """POST /rest/neteco/web/imodbus/v1/upgrade-management/confirm

        App: ``RequestApi.deviceUpdateConfirm`` → ``Observable<BaseBeanBo>``
        """
        target = "/rest/neteco/web/imodbus/v1/upgrade-management/confirm"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("POST", target, params=query or None)

    def device_upgrade_statistic(self, *, zone_id: Any = None, body: Any = None) -> Any:
        """POST /rest/dp/iotdm/lifecycle/v1/operation/log

        App: ``RequestApi.deviceUpgradeStatistic`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/dp/iotdm/lifecycle/v1/operation/log"
        hdrs: dict[str, str] = {}
        if zone_id is not None:
            hdrs["zone-id"] = str(zone_id)
        return self._c.request("POST", target, params=None, json=body, headers=hdrs or None)

    def disconnect_detect(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/station/v1/layout/inv-disconnect-detect

        App: ``RequestApi.disconnectDetect`` → ``Observable<BaseBeanBo<Object>>``

        Body ``DisconnectDetectParam``: ``inverterDn``, ``isDisconnectDetect``
        """
        target = "/rest/pvms/web/station/v1/layout/inv-disconnect-detect"
        return self._c.request("POST", target, params=None, json=body)

    def disconnect_detect_progress(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/station/v1/layout/inv-disconnect-detect-progress

        App: ``RequestApi.disconnectDetectProgress`` → ``Observable<BaseBeanBo<Map<String, Map<String, ConfigValueBo>>>>``

        Body ``DisconnectDetectProgressParam``: ``detectCheck``, ``inverterDn``, ``stationDn``
        """
        target = "/rest/pvms/web/station/v1/layout/inv-disconnect-detect-progress"
        return self._c.request("POST", target, params=None, json=body)

    def disconnect_detect_result(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/station/v1/layout/disconnect-detect-result

        App: ``RequestApi.disconnectDetectResult`` → ``Observable<BaseBeanBo<List<DetectDisconnectResultData>>>``

        Body ``DisconnectDetectProgressParam``: ``detectCheck``, ``inverterDn``, ``stationDn``
        """
        target = "/rest/pvms/web/station/v1/layout/disconnect-detect-result"
        return self._c.request("POST", target, params=None, json=body)

    def disconnect_list(self, *, station_dn: Any = None, page_no: Any = None, page_size: Any = None) -> Any:
        """GET /rest/pvms/web/station/v1/layout/can-disconnect-detect-invs

        App: ``RequestApi.disconnectList`` → ``Observable<BaseBeanBo<ChooseInvData>>``
        """
        target = "/rest/pvms/web/station/v1/layout/can-disconnect-detect-invs"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDn", station_dn)
        _add(query, "pageNo", page_no)
        _add(query, "pageSize", page_size)
        return self._c.request("GET", target, params=query or None)

    def do_complete_single_inspect(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/inspect/v1/complete

        App: ``RequestApi.doCompleteSingleInspect`` → ``Observable<BaseBeanBo<Object>>``

        Body ``SubmitInspectItemParams``: ``dn``, ``inspectItems``, ``inspectResult``, ``remark``, ``taskId``
        """
        target = "/rest/pvms/web/inspect/v1/complete"
        return self._c.request("POST", target, params=None, json=body)

    def do_request_item(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/inspect/v1/items/list

        App: ``RequestApi.doRequestItem`` → ``Observable<BaseBeanBo<BaseBeanBo<BaseBeanBo<List<InspectItems>>>>>``
        """
        target = "/rest/pvms/web/inspect/v1/items/list"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def down_load_file(self, *, file_id: Any = None, service_id: Any = None) -> Any:
        """GET /rest/pvms/web/defect/v1/downloadFile

        App: ``RequestApi.downLoadFile`` → ``Observable<BaseBeanBo<DownLoadFileBo>>``
        """
        target = "/rest/pvms/web/defect/v1/downloadFile"
        query: list[tuple[str, Any]] = []
        _add(query, "fileId", file_id)
        _add(query, "serviceId", service_id)
        return self._c.request("GET", target, params=query or None)

    def down_load_param_setting_file(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/device/v1/device-export/export-config-signals

        App: ``RequestApi.downLoadParamSettingFile`` → ``Observable<db7<ResponseBody>>``

        Body ``ParamSettingFileExportBean``: ``deviceDn``, ``timeZone``

        Returns the raw :class:`requests.Response`.
        """
        target = "/rest/dp/pvms/device/v1/device-export/export-config-signals"
        return self._c.request("POST", target, params=None, json=body, raw=True)

    def download_file_get(self, url: str) -> Any:
        """GET <url>

        App: ``RequestApi.downloadFileGet`` → ``m60<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = url
        return self._c.request("GET", target, params=None, raw=True)

    def download_file_post(self, url: str) -> Any:
        """POST <url>

        App: ``RequestApi.downloadFilePost`` → ``m60<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = url
        return self._c.request("POST", target, params=None, raw=True)

    def download_upgrade_package(self, *, body: Any = None) -> Any:
        """POST /rest/dp/iotdm/lifecycle/v1/swm/houp/download

        App: ``RequestApi.downloadUpgradePackage`` → ``Observable<db7<ResponseBody>>``

        Body ``PackageIdentity``: ``destFilePath``, ``downloadProgress``, ``downloadSuccess``, ``downloadType``, ``errorCode``, ``firmware``, ``forceDownload``, ``isFailed``, ``mBackground``, ``productFamily``, ``productType``, ``responseCode``, ``targetVersion``, ``type``, ``typeId``

        Returns the raw :class:`requests.Response`.
        """
        target = "/rest/dp/iotdm/lifecycle/v1/swm/houp/download"
        return self._c.request("POST", target, params=None, json=body, raw=True)

    def enable_user_status(self, user_id: str, *, enable: Any = None) -> Any:
        """PUT /rest/neteco/web/organization/v2/users/{user-id}/status

        App: ``RequestApi.enableUserStatus`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/neteco/web/organization/v2/users/{user-id}/status"
        target = target.replace("{user-id}", quote(str(user_id), safe=""))
        query: list[tuple[str, Any]] = []
        _add(query, "enable", enable)
        return self._c.request("PUT", target, params=query or None)

    def get(self, url: str) -> Any:
        """GET <url>

        App: ``RequestApi.get`` → ``m60<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = url
        return self._c.request("GET", target, params=None, raw=True)

    def get_air_condition_data(self, *, air_conditioning_dn: Any = None) -> Any:
        """GET /rest/pvms/web/business/v1/airconditioning/airconditioning-real-time

        App: ``RequestApi.getAirConditionData`` → ``Observable<BaseBeanBo<List<AirBean>>>``
        """
        target = "/rest/pvms/web/business/v1/airconditioning/airconditioning-real-time"
        query: list[tuple[str, Any]] = []
        _add(query, "airConditioningDn", air_conditioning_dn)
        return self._c.request("GET", target, params=query or None)

    def get_air_condition_info(self, *, air_conditioning_dn: Any = None) -> Any:
        """GET /rest/pvms/web/business/v1/airconditioning/airconditioning-basicinfo

        App: ``RequestApi.getAirConditionInfo`` → ``Observable<BaseBeanBo<List<DeviceBaseInfo>>>``
        """
        target = "/rest/pvms/web/business/v1/airconditioning/airconditioning-basicinfo"
        query: list[tuple[str, Any]] = []
        _add(query, "airConditioningDn", air_conditioning_dn)
        return self._c.request("GET", target, params=query or None)

    def get_alarm_reasons(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/fm/v1/query/csns

        App: ``RequestApi.getAlarmReasons`` → ``Observable<BaseEntityBo<List<AlarmNewListEntity>>>``
        """
        target = "/rest/pvms/fm/v1/query/csns"
        return self._c.request("POST", target, params=None, json=body)

    def get_alarm_summary(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v1/global/fusion_alarm_number

        App: ``RequestApi.getAlarmSummary`` → ``Observable<BaseEntityBo<AlarmSummary>>``

        Body ``AlarmConditionParam``: ``alarmName``, ``alarmSN``, ``appVersion``, ``cleared``, ``endTime``, ``fdn``, ``flag``, ``isAck``, ``onlySitesAndNets``, ``pageCount``, ``pageNum``, ``requestType``, ``severity``, ``siteName``, ``startTime``
        """
        target = "/rest/neteco/phoneapp/v1/global/fusion_alarm_number"
        return self._c.request("POST", target, params=None, json=body)

    def get_app_user_task(self, *, user_id: Any = None, page_no: Any = None, page_size: Any = None) -> Any:
        """GET /rest/pvms/web/appuser/v1/usertask

        App: ``RequestApi.getAppUserTask`` → ``Observable<BaseBeanBo<BaseBeanBo<UserTask>>>``
        """
        target = "/rest/pvms/web/appuser/v1/usertask"
        query: list[tuple[str, Any]] = []
        _add(query, "userId", user_id)
        _add(query, "pageNo", page_no)
        _add(query, "pageSize", page_size)
        return self._c.request("GET", target, params=query or None)

    def get_apply_admin_detail(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/organization/v1/approval/role-change/detail

        App: ``RequestApi.getApplyAdminDetail`` → ``Observable<ApplyAdminDetail>``
        """
        target = "/rest/dp/pvms/organization/v1/approval/role-change/detail"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_approval(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/organization/v2/migrate/plant-task/approval/query

        App: ``RequestApi.getApproval`` → ``Observable<BaseBeanBo<List<PendingTaskBean>>>``

        Body ``PendingTaskListParams``: ``currentPage``, ``filterCond``, ``isComplete``, ``pageSize``, ``taskId``, ``taskType``, ``createTimeRange``, ``end``, ``start``
        """
        target = "/rest/neteco/web/organization/v2/migrate/plant-task/approval/query"
        return self._c.request("POST", target, params=None, json=body)

    def get_approval_detail(self, task_id: str, *, is_complete: Any = None) -> Any:
        """GET /rest/neteco/web/organization/v2/migrate/plant-task/approval/{taskId}/detail

        App: ``RequestApi.getApprovalDetail`` → ``Observable<BaseBeanBo<List<TaskDetailStationLevel1>>>``
        """
        target = "/rest/neteco/web/organization/v2/migrate/plant-task/approval/{taskId}/detail"
        target = target.replace("{taskId}", quote(str(task_id), safe=""))
        query: list[tuple[str, Any]] = []
        _add(query, "isComplete", is_complete)
        return self._c.request("GET", target, params=query or None)

    def get_approver_list(self, *, type: Any = None) -> Any:
        """GET /rest/dp/pvms/organization/v1/approval/role-change/approver-list

        App: ``RequestApi.getApproverList`` → ``Observable<List<ApplyAdminApprover>>``
        """
        target = "/rest/dp/pvms/organization/v1/approval/role-change/approver-list"
        query: list[tuple[str, Any]] = []
        _add(query, "type", type)
        return self._c.request("GET", target, params=query or None)

    def get_auth_info_detail(self, *, locale: Any = None, client_id: Any = None) -> Any:
        """GET /rest/dp/pvms/web/nbi/v1/north-app/auth/oauth2/auth-info

        App: ``RequestApi.getAuthInfoDetail`` → ``Observable<AuthBean<AuthSingleBo>>``
        """
        target = "/rest/dp/pvms/web/nbi/v1/north-app/auth/oauth2/auth-info"
        query: list[tuple[str, Any]] = []
        _add(query, "locale", locale)
        _add(query, "clientId", client_id)
        return self._c.request("GET", target, params=query or None)

    def get_auth_info_list(self, *, locale: Any = None) -> Any:
        """GET /rest/dp/pvms/web/nbi/v1/north-app/auth/oauth2/auth-info

        App: ``RequestApi.getAuthInfoList`` → ``Observable<AuthBean<AuthSingleBo>>``
        """
        target = "/rest/dp/pvms/web/nbi/v1/north-app/auth/oauth2/auth-info"
        query: list[tuple[str, Any]] = []
        _add(query, "locale", locale)
        return self._c.request("GET", target, params=query or None)

    def get_available_station_list(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/dpoperation/v1/ess-promotion/analysis/available-station-list

        App: ``RequestApi.getAvailableStationList`` → ``Observable<BaseEntityBo<List<StoreSalesStationBean>>>``
        """
        target = "/rest/dp/pvms/dpoperation/v1/ess-promotion/analysis/available-station-list"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_battery_cluster_data(self, *, parent_dn: Any = None) -> Any:
        """GET /rest/neteco/bms/v1/energy-storage/battery-cluster-data

        App: ``RequestApi.getBatteryClusterData`` → ``Observable<BaseBeanBo<BatteryBaseBean>>``
        """
        target = "/rest/neteco/bms/v1/energy-storage/battery-cluster-data"
        query: list[tuple[str, Any]] = []
        _add(query, "parentDn", parent_dn)
        return self._c.request("GET", target, params=query or None)

    def get_change_device_energy(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/station/v1/layout/device-energy

        App: ``RequestApi.getChangeDeviceEnergy`` → ``Observable<BaseBeanBo<List<DeviceEnergy>>>``
        """
        target = "/rest/pvms/web/station/v1/layout/device-energy"
        return self._c.request("POST", target, params=None, json=body)

    def get_charge_config_info(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/device/get-config-info

        App: ``RequestApi.getChargeConfigInfo`` → ``Observable<Map<String, List<ChargeSignalBo>>>``
        """
        target = "/rest/neteco/web/homemgr/v1/device/get-config-info"
        return self._c.request("POST", target, params=None, json=body)

    def get_charge_feature(self, *, body: Any = None) -> Any:
        """POST /rest/dp/web/homemgr/v1/charger/device/chargepile-features

        App: ``RequestApi.getChargeFeature`` → ``Observable<Map<String, Map<String, Boolean>>>``
        """
        target = "/rest/dp/web/homemgr/v1/charger/device/chargepile-features"
        return self._c.request("POST", target, params=None, json=body)

    def get_charge_realtime_info(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/device/get-realtime-info

        App: ``RequestApi.getChargeRealtimeInfo`` → ``Observable<Map<String, List<ChargeSignalBo>>>``
        """
        target = "/rest/neteco/web/homemgr/v1/device/get-realtime-info"
        return self._c.request("POST", target, params=None, json=body)

    def get_charge_status(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/charger/status/charge-status

        App: ``RequestApi.getChargeStatus`` → ``Observable<Map<String, Integer>>``
        """
        target = "/rest/neteco/web/homemgr/v1/charger/status/charge-status"
        return self._c.request("POST", target, params=None, json=body)

    def get_charge_update_list(self) -> Any:
        """GET /rest/neteco/web/homemgr/v1/upgrade/query-user-tasks

        App: ``RequestApi.getChargeUpdateList`` → ``Observable<BaseBeanBo<List<DeviceUpgrade>>>``
        """
        target = "/rest/neteco/web/homemgr/v1/upgrade/query-user-tasks"
        return self._c.request("GET", target, params=None)

    def get_city_list(self, *, locale: Any = None, p_: Any = None) -> Any:
        """GET /rest/dp/pvms/dporganizationwebsite/v3/company/province-city-list

        App: ``RequestApi.getCityList`` → ``Observable<List<ProvinceCityInfoBo>>``
        """
        target = "/rest/dp/pvms/dporganizationwebsite/v3/company/province-city-list"
        query: list[tuple[str, Any]] = []
        _add(query, "locale", locale)
        _add(query, "_", p_)
        return self._c.request("GET", target, params=query or None)

    def get_clauses_releases(self, *, app_id: Any = None, is_guest: Any = None, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dpcloud/privacy/v1/clauses/releases

        App: ``RequestApi.getClausesReleases`` → ``Observable<List<LegalClauseHistory>>``
        """
        target = "/rest/dpcloud/privacy/v1/clauses/releases"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        if is_guest is not None:
            hdrs["is-guest"] = str(is_guest)
        return self._c.request("GET", target, params=query or None, headers=hdrs or None)

    def get_community_certification_info(self) -> Any:
        """GET /rest/dp/pvms/netecoorganizationservice/v1/company/community-certification-info

        App: ``RequestApi.getCommunityCertificationInfo`` → ``Observable<CommunityCertificationInfoBean>``
        """
        target = "/rest/dp/pvms/netecoorganizationservice/v1/company/community-certification-info"
        return self._c.request("GET", target, params=None)

    def get_company_bind_country_list(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/pvmswebservice/v1/featureonline/no-login/switch-status

        App: ``RequestApi.getCompanyBindCountryList`` → ``Observable<List<CompanyAreaListResponse>>``
        """
        target = "/rest/dp/pvms/pvmswebservice/v1/featureonline/no-login/switch-status"
        return self._c.request("POST", target, params=None, json=body)

    def get_company_bind_status(self, *, fs_company_dn: Any = None) -> Any:
        """GET /rest/dp/organization/v2/company/bind-status

        App: ``RequestApi.getCompanyBindStatus`` → ``Observable<CompanyBindInfo>``
        """
        target = "/rest/dp/organization/v2/company/bind-status"
        query: list[tuple[str, Any]] = []
        _add(query, "fsCompanyDn", fs_company_dn)
        return self._c.request("GET", target, params=query or None)

    def get_company_bind_switch(self, *, config_key: Any = None) -> Any:
        """GET /rest/dp/organization/v2/company/switch

        App: ``RequestApi.getCompanyBindSwitch`` → ``Observable<List<CompanyBindConfig>>``
        """
        target = "/rest/dp/organization/v2/company/switch"
        query: list[tuple[str, Any]] = []
        _add(query, "configKey", config_key)
        return self._c.request("GET", target, params=query or None)

    def get_config_center_user_manual(self, url: str) -> Any:
        """GET <url>

        App: ``RequestApi.getConfigCenterUserManual`` → ``Observable<BaseBeanBo<BrandResourceOnlineHelpConfig>>``
        """
        target = url
        return self._c.request("GET", target, params=None)

    def get_config_center_user_manual_2(self) -> Any:
        """GET /rest/dp/pvms/pvmswebservice/v1/configcenter/user-manual?configKey=app

        App: ``RequestApi.getConfigCenterUserManual`` → ``Observable<BaseBeanBo<BrandResourceOnlineHelpConfig>>``
        """
        target = "/rest/dp/pvms/pvmswebservice/v1/configcenter/user-manual?configKey=app"
        return self._c.request("GET", target, params=None)

    def get_config_center_user_manual_timestamp(self, url: str) -> Any:
        """GET <url>

        App: ``RequestApi.getConfigCenterUserManualTimestamp`` → ``Observable<Map<String, String>>``
        """
        target = url
        return self._c.request("GET", target, params=None)

    def get_config_center_user_manual_timestamp_2(self) -> Any:
        """GET /pvmsextwebsite/helpdocs/app/matedata.json

        App: ``RequestApi.getConfigCenterUserManualTimestamp`` → ``Observable<Map<String, String>>``
        """
        target = "/pvmsextwebsite/helpdocs/app/matedata.json"
        return self._c.request("GET", target, params=None)

    def get_config_signal(self, *, dn: Any = None) -> Any:
        """GET /rest/pvms/web/device/v1/deviceExt/get-config-signals

        App: ``RequestApi.getConfigSignal`` → ``Observable<BaseEntityBo<List<ConfigSignalBo>>>``
        """
        target = "/rest/pvms/web/device/v1/deviceExt/get-config-signals"
        query: list[tuple[str, Any]] = []
        _add(query, "dn", dn)
        return self._c.request("GET", target, params=query or None)

    def get_config_signal_2(self, *, dn: Any = None, change_param: Any = None) -> Any:
        """GET /rest/pvms/web/device/v1/deviceExt/get-config-signals

        App: ``RequestApi.getConfigSignal`` → ``Observable<BaseEntityBo<List<ConfigSignalBo>>>``
        """
        target = "/rest/pvms/web/device/v1/deviceExt/get-config-signals"
        query: list[tuple[str, Any]] = []
        _add(query, "dn", dn)
        _add(query, "changeParam", change_param)
        return self._c.request("GET", target, params=query or None)

    def get_container_info(self, *, device_dn: Any = None) -> Any:
        """GET /rest/pvms/web/business/v1/container/detail-basic

        App: ``RequestApi.getContainerInfo`` → ``Observable<BaseBeanBo<List<DeviceBaseInfo>>>``
        """
        target = "/rest/pvms/web/business/v1/container/detail-basic"
        query: list[tuple[str, Any]] = []
        _add(query, "deviceDn", device_dn)
        return self._c.request("GET", target, params=query or None)

    def get_credential(self) -> Any:
        """GET /rest/dp/pvms/web/nbi/v2/application-credential

        App: ``RequestApi.getCredential`` → ``Observable<BaseBeanBo<CredentialBean>>``
        """
        target = "/rest/dp/pvms/web/nbi/v2/application-credential"
        return self._c.request("GET", target, params=None)

    def get_custom_operation_msg(self, *, msg_type: Any = None) -> Any:
        """GET /rest/dp/pvms/dpoperation/message/v1/operation-msg/validmsg

        App: ``RequestApi.getCustomOperationMsg`` → ``Observable<CustomOperationMsgBean>``
        """
        target = "/rest/dp/pvms/dpoperation/message/v1/operation-msg/validmsg"
        query: list[tuple[str, Any]] = []
        _add(query, "msgType", msg_type)
        return self._c.request("GET", target, params=query or None)

    def get_custom_operation_msg_by_id(self, *, msg_id: Any = None) -> Any:
        """GET /rest/dp/pvms/dpoperation/message/v1/operation-msg/validmsg

        App: ``RequestApi.getCustomOperationMsgById`` → ``Observable<CustomOperationMsgBean>``
        """
        target = "/rest/dp/pvms/dpoperation/message/v1/operation-msg/validmsg"
        query: list[tuple[str, Any]] = []
        _add(query, "msgId", msg_id)
        return self._c.request("GET", target, params=query or None)

    def get_data(self, url: str, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET <url>

        App: ``RequestApi.getData`` → ``Observable<Object>``
        """
        target = url
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_dc_info(self, *, dc_to_dc_dn: Any = None) -> Any:
        """GET /rest/pvms/web/business/v1/dctodc/dctodc-realtime

        App: ``RequestApi.getDcInfo`` → ``Observable<BaseBeanBo<DcBaseInfo>>``
        """
        target = "/rest/pvms/web/business/v1/dctodc/dctodc-realtime"
        query: list[tuple[str, Any]] = []
        _add(query, "dcToDcDn", dc_to_dc_dn)
        return self._c.request("GET", target, params=query or None)

    def get_declare_read_status(self, *, typecode: Any = None) -> Any:
        """GET /rest/dp/pvms/privacy/v1/sign/agree-status

        App: ``RequestApi.getDeclareReadStatus`` → ``Observable<BaseBeanBo<DeclareInfoBo>>``
        """
        target = "/rest/dp/pvms/privacy/v1/sign/agree-status"
        query: list[tuple[str, Any]] = []
        _add(query, "typecode", typecode)
        return self._c.request("GET", target, params=query or None)

    def get_deployment_site(self) -> Any:
        """GET /rest/dp/pvms/pvmswebsite/v1/deployment

        App: ``RequestApi.getDeploymentSite`` → ``Observable<RegionSiteBean>``
        """
        target = "/rest/dp/pvms/pvmswebsite/v1/deployment"
        return self._c.request("GET", target, params=None)

    def get_device_info(self, *, dn: Any = None) -> Any:
        """POST /rest/neteco/web/config/device/v2/device-status-query

        App: ``RequestApi.getDeviceInfo`` → ``Observable<BaseEntityBo<DeviceStatusQueryBo>>``
        """
        target = "/rest/neteco/web/config/device/v2/device-status-query"
        query: list[tuple[str, Any]] = []
        _add(query, "dn", dn)
        return self._c.request("POST", target, params=query or None)

    def get_device_information(self, *, device_dn: Any = None, signals: Any = None) -> Any:
        """GET /rest/pvms/web/business/v1/container/right-information

        App: ``RequestApi.getDeviceInformation`` → ``Observable<BaseBeanBo<List<DeviceInformation>>>``
        """
        target = "/rest/pvms/web/business/v1/container/right-information"
        query: list[tuple[str, Any]] = []
        _add(query, "deviceDn", device_dn)
        _add(query, "signals", signals)
        return self._c.request("GET", target, params=query or None)

    def get_device_realtime_info(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /rest/neteco/monitor/v1/signal/common/sampling-signal

        App: ``RequestApi.getDeviceRealtimeInfo`` → ``Observable<BaseEntityBo<DeviceRealtimeInfoBean>>``
        """
        target = "/rest/neteco/monitor/v1/signal/common/sampling-signal"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def get_device_show_enable(self) -> Any:
        """GET /rest/dp/pvms/web/v1/cm-switch

        App: ``RequestApi.getDeviceShowEnable`` → ``Observable<DeviceShowEnableBo>``
        """
        target = "/rest/dp/pvms/web/v1/cm-switch"
        return self._c.request("GET", target, params=None)

    def get_device_signals(self, *, dn: Any = None, signal_ids: Any = None) -> Any:
        """GET /rest/pvms/web/device/v1/deviceExt/get-device-signals

        App: ``RequestApi.getDeviceSignals`` → ``Observable<BaseBeanBo<List<ConfigValueBo>>>``
        """
        target = "/rest/pvms/web/device/v1/deviceExt/get-device-signals"
        query: list[tuple[str, Any]] = []
        _add(query, "dn", dn)
        _add(query, "signalIds", signal_ids)
        return self._c.request("GET", target, params=query or None)

    def get_device_signals_new(self, *, dn: Any = None, signal_ids: Any = None) -> Any:
        """GET /rest/pvms/web/device/v1/deviceExt/get-device-signals

        App: ``RequestApi.getDeviceSignalsNew`` → ``Observable<BaseBeanBo<List<ConfigSignalDisplayListItemBean>>>``
        """
        target = "/rest/pvms/web/device/v1/deviceExt/get-device-signals"
        query: list[tuple[str, Any]] = []
        _add(query, "dn", dn)
        _add(query, "signalIds", signal_ids)
        return self._c.request("GET", target, params=query or None)

    def get_device_statistics_signal(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/device/history/device-statistics-signal

        App: ``RequestApi.getDeviceStatisticsSignal`` → ``Observable<Map<String, List<ChargeSignalBo>>>``
        """
        target = "/rest/neteco/web/homemgr/v1/device/history/device-statistics-signal"
        return self._c.request("POST", target, params=None, json=body)

    def get_device_upgrade(self, *, page_no: Any = None, page_size: Any = None) -> Any:
        """GET /rest/neteco/web/imodbus/v1/upgrade-management/notes

        App: ``RequestApi.getDeviceUpgrade`` → ``Observable<BaseBeanBo<BaseBeanBo<List<DeviceUpgrade>>>>``
        """
        target = "/rest/neteco/web/imodbus/v1/upgrade-management/notes"
        query: list[tuple[str, Any]] = []
        _add(query, "pageNo", page_no)
        _add(query, "pageSize", page_size)
        return self._c.request("GET", target, params=query or None)

    def get_device_verify_code(self, *, sn: Any = None, dn: Any = None, random_val: Any = None) -> Any:
        """GET /rest/dp/pvms/device/v1/verifycode

        App: ``RequestApi.getDeviceVerifyCode`` → ``Observable<DeviceVerifyCodeBo>``
        """
        target = "/rest/dp/pvms/device/v1/verifycode"
        query: list[tuple[str, Any]] = []
        _add(query, "sn", sn)
        _add(query, "dn", dn)
        _add(query, "randomVal", random_val)
        return self._c.request("GET", target, params=query or None)

    def get_dg_cost_status(self, *, dn: Any = None) -> Any:
        """GET /rest/dp/pvms/web/station/v1/dg-power-cost

        App: ``RequestApi.getDgCostStatus`` → ``Observable<DgPowerCostBean>``
        """
        target = "/rest/dp/pvms/web/station/v1/dg-power-cost"
        query: list[tuple[str, Any]] = []
        _add(query, "dn", dn)
        return self._c.request("GET", target, params=query or None)

    def get_dn_buy_tariffs(self, dn: str, *, app_id: Any = None, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/tariffs

        App: ``RequestApi.getDnBuyTariffs`` → ``Observable<PriceBuyTariffs>``
        """
        target = "/rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/tariffs"
        target = target.replace("{dn}", quote(str(dn), safe=""))
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("GET", target, params=query or None, headers=hdrs or None)

    def get_dpa_user_status(self) -> Any:
        """GET /rest/dp/pvms/pvmsextwebservice/v1/dpa/manage/user-status

        App: ``RequestApi.getDpaUserStatus`` → ``Observable<DPAInfoBean>``
        """
        target = "/rest/dp/pvms/pvmsextwebservice/v1/dpa/manage/user-status"
        return self._c.request("GET", target, params=None)

    def get_effective_tariffs(self, dn: str, *, app_id: Any = None) -> Any:
        """GET /rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/effective-tariff

        App: ``RequestApi.getEffectiveTariffs`` → ``Observable<PriceEffectiveTariff>``
        """
        target = "/rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/effective-tariff"
        target = target.replace("{dn}", quote(str(dn), safe=""))
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("GET", target, params=None, headers=hdrs or None)

    def get_emma_device_detail(self, *, dn: Any = None) -> Any:
        """GET /rest/dp/pvms/device/v1/load/hems-device-detail

        App: ``RequestApi.getEmmaDeviceDetail`` → ``Observable<BaseBeanBo<HemsPowerUseDeviceBean>>``
        """
        target = "/rest/dp/pvms/device/v1/load/hems-device-detail"
        query: list[tuple[str, Any]] = []
        _add(query, "dn", dn)
        return self._c.request("GET", target, params=query or None)

    def get_emma_re_model_support_status(self, *, station_dn_id: Any = None) -> Any:
        """GET /rest/dp/pvms/device/v1/migrate/data/emma/station-support

        App: ``RequestApi.getEmmaReModelSupportStatus`` → ``Observable<EmmaRemodelSupportBo>``
        """
        target = "/rest/dp/pvms/device/v1/migrate/data/emma/station-support"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDnId", station_dn_id)
        return self._c.request("GET", target, params=query or None)

    def get_emma_re_model_task(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/device/v1/migrate/data/emma/task

        App: ``RequestApi.getEmmaReModelTask`` → ``Observable<EmmaRemodelTaskBo>``
        """
        target = "/rest/dp/pvms/device/v1/migrate/data/emma/task"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_esu_info(self, *, dn: Any = None) -> Any:
        """GET /rest/neteco/bms/v1/energy-storage/bcu/bcu-data

        App: ``RequestApi.getEsuInfo`` → ``Observable<BaseBeanBo<BcuData>>``
        """
        target = "/rest/neteco/bms/v1/energy-storage/bcu/bcu-data"
        query: list[tuple[str, Any]] = []
        _add(query, "dn", dn)
        return self._c.request("GET", target, params=query or None)

    def get_event_categories(self) -> Any:
        """GET /rest/dp/pvms/event/v1/event/categories

        App: ``RequestApi.getEventCategories`` → ``Observable<List<EventCategory>>``
        """
        target = "/rest/dp/pvms/event/v1/event/categories"
        return self._c.request("GET", target, params=None)

    def get_event_records(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/event/v1/event/records

        App: ``RequestApi.getEventRecords`` → ``Observable<EventResult>``
        """
        target = "/rest/dp/pvms/event/v1/event/records"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_fault_list(self, *, update_time: Any = None, page_size: Any = None, page_no: Any = None) -> Any:
        """GET /rest/dp/pvms/faultmanagement/v1/maintenance/fault-list-by-time

        App: ``RequestApi.getFaultList`` → ``Observable<PageFaultResponse>``
        """
        target = "/rest/dp/pvms/faultmanagement/v1/maintenance/fault-list-by-time"
        query: list[tuple[str, Any]] = []
        _add(query, "updateTime", update_time)
        _add(query, "pageSize", page_size)
        _add(query, "pageNo", page_no)
        return self._c.request("GET", target, params=query or None)

    def get_feature_tag(self, *, device_dn: Any = None, feature_tag: Any = None) -> Any:
        """GET /rest/dp/pvms/device/v1/feature/get-feature-tag

        App: ``RequestApi.getFeatureTag`` → ``Observable<FeatureTagBean>``
        """
        target = "/rest/dp/pvms/device/v1/feature/get-feature-tag"
        query: list[tuple[str, Any]] = []
        _add(query, "deviceDn", device_dn)
        _add(query, "featureTag", feature_tag)
        return self._c.request("GET", target, params=query or None)

    def get_grid_tariffs(self, *, app_id: Any = None, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/elecpriceservice/v1/ongrid-tariff

        App: ``RequestApi.getGridTariffs`` → ``Observable<PriceOnGridTariff>``
        """
        target = "/rest/dp/elecpriceservice/v1/ongrid-tariff"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("GET", target, params=query or None, headers=hdrs or None)

    def get_h5_function_list(self, url: str) -> Any:
        """GET <url>

        App: ``RequestApi.getH5FunctionList`` → ``Observable<H5FunctionResponse>``
        """
        target = url
        return self._c.request("GET", target, params=None)

    def get_h5_weather_list(self, url: str) -> Any:
        """GET <url>

        App: ``RequestApi.getH5WeatherList`` → ``Observable<H5WeatherResponse>``
        """
        target = url
        return self._c.request("GET", target, params=None)

    def get_home_device_cards(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/device/v1/load/homepage-cards

        App: ``RequestApi.getHomeDeviceCards`` → ``Observable<CardDataBean>``
        """
        target = "/rest/dp/pvms/device/v1/load/homepage-cards"
        return self._c.request("POST", target, params=None, json=body)

    def get_ins_pacts_details(self, *, task_id: Any = None) -> Any:
        """GET /rest/pvms/web/inspect/v1/detail

        App: ``RequestApi.getInsPactsDetails`` → ``Observable<BaseBeanBo<TaskDetailBean>>``
        """
        target = "/rest/pvms/web/inspect/v1/detail"
        query: list[tuple[str, Any]] = []
        _add(query, "taskId", task_id)
        return self._c.request("GET", target, params=query or None)

    def get_ins_pacts_plant_history(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/inspect/v1/listhistory

        App: ``RequestApi.getInsPactsPlantHistory`` → ``Observable<BaseBeanBo<List<StationHistoryPatrolBean>>>``
        """
        target = "/rest/pvms/web/inspect/v1/listhistory"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_invite_status(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/organization/v2/users/get-user-reg-sts

        App: ``RequestApi.getInviteStatus`` → ``Observable<BaseEntityBo<Integer>>``
        """
        target = "/rest/neteco/web/organization/v2/users/get-user-reg-sts"
        return self._c.request("POST", target, params=None, json=body)

    def get_latest_shedding(self, *, plant_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/energy/storage/v1/loadshedding/current-schedule

        App: ``RequestApi.getLatestShedding`` → ``Observable<Map<String, Object>>``
        """
        target = "/rest/dp/pvms/energy/storage/v1/loadshedding/current-schedule"
        query: list[tuple[str, Any]] = []
        _add(query, "plantDn", plant_dn)
        return self._c.request("GET", target, params=query or None)

    def get_load_shedding_region(self, *, plant_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/energy/storage/v1/loadshedding/query-areas

        App: ``RequestApi.getLoadSheddingRegion`` → ``Observable<BaseEntityBo<LoadSheddingRegionResultBo>>``
        """
        target = "/rest/dp/pvms/energy/storage/v1/loadshedding/query-areas"
        query: list[tuple[str, Any]] = []
        _add(query, "plantDn", plant_dn)
        return self._c.request("GET", target, params=query or None)

    def get_load_shedding_switch_status(self, *, plant_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/energy/storage/v1/loadshedding/switch

        App: ``RequestApi.getLoadSheddingSwitchStatus`` → ``Observable<BaseEntityBo<LoadSheddingSwitchStatusBo>>``
        """
        target = "/rest/dp/pvms/energy/storage/v1/loadshedding/switch"
        query: list[tuple[str, Any]] = []
        _add(query, "plantDn", plant_dn)
        return self._c.request("GET", target, params=query or None)

    def get_management_item(self) -> Any:
        """GET /rest/pvms/web/management/v1/config/get_management_item

        App: ``RequestApi.getManagementItem`` → ``Observable<BaseBeanBo<List<ManagementItem>>>``
        """
        target = "/rest/pvms/web/management/v1/config/get_management_item"
        return self._c.request("GET", target, params=None)

    def get_marketing_push_operation(self) -> Any:
        """GET /rest/dp/pvms/dpoperation/v1/promotion/marketing-push/status

        App: ``RequestApi.getMarketingPushOperation`` → ``Observable<BaseEntityBo<ReceiveNotificationBean>>``
        """
        target = "/rest/dp/pvms/dpoperation/v1/promotion/marketing-push/status"
        return self._c.request("GET", target, params=None)

    def get_message_center_info(self) -> Any:
        """GET /rest/dp/pvms/message/v1/message-count

        App: ``RequestApi.getMessageCenterInfo`` → ``Observable<MessageCenterInfo>``
        """
        target = "/rest/dp/pvms/message/v1/message-count"
        return self._c.request("GET", target, params=None)

    def get_nation_code_list(self, *, locale: Any = None) -> Any:
        """GET /rest/dp/uidm/users/v1/getRegionCode

        App: ``RequestApi.getNationCodeList`` → ``Observable<BaseBeanBo<List<ZoneItemBo>>>``
        """
        target = "/rest/dp/uidm/users/v1/getRegionCode"
        query: list[tuple[str, Any]] = []
        _add(query, "locale", locale)
        return self._c.request("GET", target, params=query or None)

    def get_okta_login_url(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/uidm/oauth/v1/idp/saml/authorize

        App: ``RequestApi.getOktaLoginUrl`` → ``Observable<Map<String, String>>``
        """
        target = "/rest/dp/uidm/oauth/v1/idp/saml/authorize"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_optimizer_search_progress(self, *, device_dn: Any = None, start_search_task: Any = None) -> Any:
        """GET /rest/pvms/web/device/v1/optimizer-search-progress

        App: ``RequestApi.getOptimizerSearchProgress`` → ``Observable<BaseBeanBo<OptimizerSearchProgress>>``
        """
        target = "/rest/pvms/web/device/v1/optimizer-search-progress"
        query: list[tuple[str, Any]] = []
        _add(query, "deviceDn", device_dn)
        _add(query, "startSearchTask", start_search_task)
        return self._c.request("GET", target, params=query or None)

    def get_orb_domain_remind_installer(self, *, station_dn_id: Any = None) -> Any:
        """GET /rest/dp/pvms/device/v1/oem/station-modify-connect-addr

        App: ``RequestApi.getOrbDomainRemindInstaller`` → ``Observable<OrbDomainRemindBean>``
        """
        target = "/rest/dp/pvms/device/v1/oem/station-modify-connect-addr"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDnId", station_dn_id)
        return self._c.request("GET", target, params=query or None)

    def get_orb_domain_remind_owner(self) -> Any:
        """GET /rest/dp/pvms/device/v1/oem/user-modify-connect-addr

        App: ``RequestApi.getOrbDomainRemindOwner`` → ``Observable<OrbDomainRemindBean>``
        """
        target = "/rest/dp/pvms/device/v1/oem/user-modify-connect-addr"
        return self._c.request("GET", target, params=None)

    def get_organization_company_by_user(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/phoneapp/v2/fusionsolarbusiness/company/getorganizationcompanybyuser

        App: ``RequestApi.getOrganizationCompanyByUser`` → ``Observable<BaseBeanBo<CompanyInfoBo>>``
        """
        target = "/rest/neteco/phoneapp/v2/fusionsolarbusiness/company/getorganizationcompanybyuser"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_owner_auth_info(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/dporganizationwebsite/v2/msp/authorization

        App: ``RequestApi.getOwnerAuthInfo`` → ``Observable<OwnerAuthInfo>``
        """
        target = "/rest/dp/pvms/dporganizationwebsite/v2/msp/authorization"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_owner_auth_info_v2(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/dporganizationwebsite/v2/msp/authorization/company-station

        App: ``RequestApi.getOwnerAuthInfoV2`` → ``Observable<StationAuthStateOwnerAuthInfo>``
        """
        target = "/rest/dp/pvms/dporganizationwebsite/v2/msp/authorization/company-station"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_param_setting_support_moc_ids(self, *, device_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/device/v1/device-export/support-export-config-signals

        App: ``RequestApi.getParamSettingSupportMocIds`` → ``Observable<ParamSettingExportBean>``
        """
        target = "/rest/dp/pvms/device/v1/device-export/support-export-config-signals"
        query: list[tuple[str, Any]] = []
        _add(query, "deviceDn", device_dn)
        return self._c.request("GET", target, params=query or None)

    def get_patrol_lists(self, inspect_or_defect: str, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/{inspectOrDefect}/v1/listTodoProcess

        App: ``RequestApi.getPatrolLists`` → ``Observable<BaseBeanBo<TodoTaskData>>``
        """
        target = "/rest/pvms/web/{inspectOrDefect}/v1/listTodoProcess"
        target = target.replace("{inspectOrDefect}", quote(str(inspect_or_defect), safe=""))
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_pcs_curr_info(self, *, device_dn: Any = None) -> Any:
        """GET /rest/pvms/web/business/v1/station/pcs-sycn-data

        App: ``RequestApi.getPcsCurrInfo`` → ``Observable<BaseBeanBo<List<DeviceRealTimeInfoBo>>>``
        """
        target = "/rest/pvms/web/business/v1/station/pcs-sycn-data"
        query: list[tuple[str, Any]] = []
        _add(query, "deviceDn", device_dn)
        return self._c.request("GET", target, params=query or None)

    def get_pcs_dc_info(self, *, device_dn: Any = None) -> Any:
        """GET /rest/pvms/web/business/v1/station/pcs-station-view

        App: ``RequestApi.getPcsDCInfo`` → ``Observable<BaseBeanBo<PcsDCInfo>>``
        """
        target = "/rest/pvms/web/business/v1/station/pcs-station-view"
        query: list[tuple[str, Any]] = []
        _add(query, "deviceDn", device_dn)
        return self._c.request("GET", target, params=query or None)

    def get_pcs_info(self, *, device_dn: Any = None) -> Any:
        """GET /rest/pvms/web/business/v1/station/pcs-basic-data

        App: ``RequestApi.getPcsInfo`` → ``Observable<BaseBeanBo<List<DeviceBaseInfo>>>``
        """
        target = "/rest/pvms/web/business/v1/station/pcs-basic-data"
        query: list[tuple[str, Any]] = []
        _add(query, "deviceDn", device_dn)
        return self._c.request("GET", target, params=query or None)

    def get_pending_task_list(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/organization-website/v1/approval/list

        App: ``RequestApi.getPendingTaskList`` → ``Observable<BaseDataBo<List<NewPendingTaskBean>>>``

        Body ``PendingTaskListParams``: ``currentPage``, ``filterCond``, ``isComplete``, ``pageSize``, ``taskId``, ``taskType``, ``createTimeRange``, ``end``, ``start``
        """
        target = "/rest/dp/pvms/organization-website/v1/approval/list"
        return self._c.request("POST", target, params=None, json=body)

    def get_physics_view_page_list(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/station/v1/layout/sheet/query-sheets

        App: ``RequestApi.getPhysicsViewPageList`` → ``Observable<BaseBeanBo<List<PhysicViewListBo>>>``

        Body ``GetPhysicViewListParam``: ``pageNo``, ``pageSize``, ``stationDn``
        """
        target = "/rest/pvms/web/station/v1/layout/sheet/query-sheets"
        return self._c.request("POST", target, params=None, json=body)

    def get_plant_authorized_detail(self, task_id: str) -> Any:
        """GET /rest/dp/pvms/organization-website/v1/apply2authorization/{taskId}/detail

        App: ``RequestApi.getPlantAuthorizedDetail`` → ``Observable<BaseDataBo<AuthorizedTaskDetail>>``
        """
        target = "/rest/dp/pvms/organization-website/v1/apply2authorization/{taskId}/detail"
        target = target.replace("{taskId}", quote(str(task_id), safe=""))
        return self._c.request("GET", target, params=None)

    def get_plant_default_price(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/electricityprice/get-default-price

        App: ``RequestApi.getPlantDefaultPrice`` → ``Observable<BaseBeanBo<UpdatedPriceBo>>``
        """
        target = "/rest/pvms/web/electricityprice/get-default-price"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_plant_price(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/electricityprice/get-price

        App: ``RequestApi.getPlantPrice`` → ``Observable<BaseBeanBo<List<UpdatedPriceBo>>>``
        """
        target = "/rest/pvms/web/electricityprice/get-price"
        return self._c.request("POST", target, params=None, json=body)

    def get_privilege(self) -> Any:
        """GET /rest/dp/pvms/web/nbi/v2/application-privilege

        App: ``RequestApi.getPrivilege`` → ``Observable<BaseBeanBo<CredentialBean>>``
        """
        target = "/rest/dp/pvms/web/nbi/v2/application-privilege"
        return self._c.request("GET", target, params=None)

    def get_questionnaire(self) -> Any:
        """GET /rest/neteco/phoneapp/v1/fusionsolarbusiness/questionnaire

        App: ``RequestApi.getQuestionnaire`` → ``Observable<BaseEntityBo<String>>``
        """
        target = "/rest/neteco/phoneapp/v1/fusionsolarbusiness/questionnaire"
        return self._c.request("GET", target, params=None)

    def get_region_cloud_switch(self) -> Any:
        """GET /rest/dp/global/router/v1/region/er/region/cloudswitch

        App: ``RequestApi.getRegionCloudSwitch`` → ``Observable<BaseBeanBo<CloudRegionBo>>``
        """
        target = "/rest/dp/global/router/v1/region/er/region/cloudswitch"
        return self._c.request("GET", target, params=None)

    def get_release_note_list(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/releasenotes/v1/config/packages-info

        App: ``RequestApi.getReleaseNoteList`` → ``Observable<BaseDataBo<List<ReleaseNotePackageInfo>>>``
        """
        target = "/rest/dp/pvms/releasenotes/v1/config/packages-info"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_risk_control(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/webservice/v1/validate/text-risk-control

        App: ``RequestApi.getRiskControl`` → ``Observable<BaseEntityBo>``
        """
        target = "/rest/dp/pvms/webservice/v1/validate/text-risk-control"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_sdr_area(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/station/smart-disaster/v1/area

        App: ``RequestApi.getSdrArea`` → ``Observable<List<SdrDisasterAreaInfo>>``
        """
        target = "/rest/dp/pvms/station/smart-disaster/v1/area"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_sdr_history_info(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/energy/storage/v1/smart-disaster-recovery/history-warning

        App: ``RequestApi.getSDRHistoryInfo`` → ``Observable<BaseEntityBo<SDRWarningHisData>>``
        """
        target = "/rest/dp/pvms/energy/storage/v1/smart-disaster-recovery/history-warning"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_sdr_warning_info(self, *, dn_id: Any = None) -> Any:
        """GET /rest/dp/pvms/energy/storage/v1/smart-disaster-recovery/current-warning

        App: ``RequestApi.getSDRWarningInfo`` → ``Observable<BaseEntityBo<SDRWarningCurData>>``
        """
        target = "/rest/dp/pvms/energy/storage/v1/smart-disaster-recovery/current-warning"
        query: list[tuple[str, Any]] = []
        _add(query, "dnId", dn_id)
        return self._c.request("GET", target, params=query or None)

    def get_shedding_basic_soc(self, *, plant_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/energy/storage/v1/loadshedding/full-soc/config

        App: ``RequestApi.getSheddingBasicSoc`` → ``Observable<BaseEntityBo<Map<String, Integer>>>``
        """
        target = "/rest/dp/pvms/energy/storage/v1/loadshedding/full-soc/config"
        query: list[tuple[str, Any]] = []
        _add(query, "plantDn", plant_dn)
        return self._c.request("GET", target, params=query or None)

    def get_shedding_open_status(self, *, plant_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/energy/storage/v1/loadshedding/enable

        App: ``RequestApi.getSheddingOpenStatus`` → ``Observable<LoadSheddingEnableBo>``
        """
        target = "/rest/dp/pvms/energy/storage/v1/loadshedding/enable"
        query: list[tuple[str, Any]] = []
        _add(query, "plantDn", plant_dn)
        return self._c.request("GET", target, params=query or None)

    def get_shedding_period_soc(self, *, plant_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/energy/storage/v1/loadshedding/sharing-soc/config

        App: ``RequestApi.getSheddingPeriodSoc`` → ``Observable<Map<String, Object>>``
        """
        target = "/rest/dp/pvms/energy/storage/v1/loadshedding/sharing-soc/config"
        query: list[tuple[str, Any]] = []
        _add(query, "plantDn", plant_dn)
        return self._c.request("GET", target, params=query or None)

    def get_shedding_schedule(self, *, plant_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/energy/storage/v1/loadshedding/schedule

        App: ``RequestApi.getSheddingSchedule`` → ``Observable<BaseEntityBo<List<LoadSheddingDailyScheduleBo>>>``
        """
        target = "/rest/dp/pvms/energy/storage/v1/loadshedding/schedule"
        query: list[tuple[str, Any]] = []
        _add(query, "plantDn", plant_dn)
        return self._c.request("GET", target, params=query or None)

    def get_shedding_schedule_all(self, *, plant_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/energy/storage/v1/loadshedding/schedule/all

        App: ``RequestApi.getSheddingScheduleAll`` → ``Observable<LoadSheddingScheduleAllResponse>``
        """
        target = "/rest/dp/pvms/energy/storage/v1/loadshedding/schedule/all"
        query: list[tuple[str, Any]] = []
        _add(query, "plantDn", plant_dn)
        return self._c.request("GET", target, params=query or None)

    def get_shedding_switch_v2_emma(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/switch/v2/emma

        App: ``RequestApi.getSheddingSwitchV2Emma`` → ``Observable<LoadSheddingEnableAndSwitchBo>``
        """
        target = "/rest/dp/pvms/switch/v2/emma"
        return self._c.request("POST", target, params=None, json=body)

    def get_show_task_lists(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/inspect/v1/showtask

        App: ``RequestApi.getShowTaskLists`` → ``Observable<BaseBeanBo<ShowTaskBeanBo>>``
        """
        target = "/rest/pvms/web/inspect/v1/showtask"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_station_afc_status(self, *, fdn: Any = None) -> Any:
        """GET /rest/neteco/phoneapp/v2/fusionsolarbusiness/station/getAFCIState

        App: ``RequestApi.getStationAfcStatus`` → ``Observable<BaseBeanBo<String>>``
        """
        target = "/rest/neteco/phoneapp/v2/fusionsolarbusiness/station/getAFCIState"
        query: list[tuple[str, Any]] = []
        _add(query, "fdn", fdn)
        return self._c.request("GET", target, params=query or None)

    def get_station_device_type(self, *, station_dn: Any = None) -> Any:
        """GET /rest/pvms/web/station/v1/overview/station-device-type

        App: ``RequestApi.getStationDeviceType`` → ``Observable<StationDeviceType>``
        """
        target = "/rest/pvms/web/station/v1/overview/station-device-type"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDn", station_dn)
        return self._c.request("GET", target, params=query or None)

    def get_station_price_new(self, *, dn_list: Any = None, app_id: Any = None) -> Any:
        """GET /rest/dp/elecpriceservice/v1/tariff-management/stations/all-tariff/version

        App: ``RequestApi.getStationPriceNew`` → ``Observable<List<StationPriceStateBo>>``
        """
        target = "/rest/dp/elecpriceservice/v1/tariff-management/stations/all-tariff/version"
        query: list[tuple[str, Any]] = []
        _add(query, "dnList", dn_list)
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("GET", target, params=query or None, headers=hdrs or None)

    def get_station_support_auth(self, *, station_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/website/v1/ownerauth/owner-auth-dn

        App: ``RequestApi.getStationSupportAuth`` → ``Observable<StationAuthState>``
        """
        target = "/rest/dp/pvms/website/v1/ownerauth/owner-auth-dn"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDn", station_dn)
        return self._c.request("GET", target, params=query or None)

    def get_station_upgrade_status(self, *, station_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/station/v1/station-is-upgrading

        App: ``RequestApi.getStationUpgradeStatus`` → ``Observable<Boolean>``
        """
        target = "/rest/dp/pvms/station/v1/station-is-upgrading"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDn", station_dn)
        return self._c.request("GET", target, params=query or None)

    def get_storage_working_mode(self, *, plant_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/dpaiplugin/v1/aifc/storage/app/working-mode

        App: ``RequestApi.getStorageWorkingMode`` → ``Observable<BaseEntityBo<StorageWorkingMode>>``
        """
        target = "/rest/dp/pvms/dpaiplugin/v1/aifc/storage/app/working-mode"
        query: list[tuple[str, Any]] = []
        _add(query, "plantDn", plant_dn)
        return self._c.request("GET", target, params=query or None)

    def get_support_language_list(self) -> Any:
        """GET /rest/dp/pvms/pvmswebsite/v1/languages

        App: ``RequestApi.getSupportLanguageList`` → ``Observable<List<String>>``
        """
        target = "/rest/dp/pvms/pvmswebsite/v1/languages"
        return self._c.request("GET", target, params=None)

    def get_third_party_account_url(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/uidm/users/v1/user/idp/info

        App: ``RequestApi.getThirdPartyAccountUrl`` → ``Observable<List<ThreePartAccountBo>>``
        """
        target = "/rest/dp/uidm/users/v1/user/idp/info"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_this_moment_description(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/dpaiplugin/v1/aifc/scheduling-analysis/app/description

        App: ``RequestApi.getThisMomentDescription`` → ``Observable<BaseBeanBo<ThisMomentDescription>>``
        """
        target = "/rest/dp/pvms/dpaiplugin/v1/aifc/scheduling-analysis/app/description"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_time_zone_by_area(self, *, area_id: Any = None) -> Any:
        """GET /rest/dp/pvms/web/timezone/v1/timezone

        App: ``RequestApi.getTimeZoneByArea`` → ``Observable<BaseDataBo<SingleTimeZoneIdBo>>``
        """
        target = "/rest/dp/pvms/web/timezone/v1/timezone"
        query: list[tuple[str, Any]] = []
        _add(query, "areaId", area_id)
        return self._c.request("GET", target, params=query or None)

    def get_two_verify_status_owner(self) -> Any:
        """GET /rest/dp/uidm/users/v1/user/security-strategy-info

        App: ``RequestApi.getTwoVerifyStatusOwner`` → ``Observable<BaseBeanBo<Map<String, Object>>>``
        """
        target = "/rest/dp/uidm/users/v1/user/security-strategy-info"
        return self._c.request("GET", target, params=None)

    def get_uniportal_login_url(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/netecoorganizationservice/v1/users/uniportal-authorization

        App: ``RequestApi.getUniportalLoginUrl`` → ``Observable<Map<String, String>>``
        """
        target = "/rest/dp/pvms/netecoorganizationservice/v1/users/uniportal-authorization"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_unread_events_count(self) -> Any:
        """GET /rest/dp/pvms/event/v1/event/unread-records-count

        App: ``RequestApi.getUnreadEventsCount`` → ``Observable<Map<String, Integer>>``
        """
        target = "/rest/dp/pvms/event/v1/event/unread-records-count"
        return self._c.request("GET", target, params=None)

    def get_user_code(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v1/authenticate/v1/getphoneverificationcode

        App: ``RequestApi.getUserCode`` → ``Observable<BaseBeanBo<GetMessageCode>>``

        Body ``GetUserPhoneVerifyCode``: ``code``, ``content``, ``duration``, ``identity``, ``method``, ``nationCode``, ``organizationId``, ``scene``, ``subject``, ``type``, ``userId``
        """
        target = "/rest/neteco/phoneapp/v1/authenticate/v1/getphoneverificationcode"
        return self._c.request("POST", target, params=None, json=body)

    def get_user_confirmations_clauses(self, *, app_id: Any = None, client_version: Any = None) -> Any:
        """GET /rest/dpcloud/privacy/v1/clauses/user/confirmations

        App: ``RequestApi.getUserConfirmationsClauses`` → ``Observable<List<LegalClause>>``
        """
        target = "/rest/dpcloud/privacy/v1/clauses/user/confirmations"
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        if client_version is not None:
            hdrs["client-version"] = str(client_version)
        return self._c.request("GET", target, params=None, headers=hdrs or None)

    def guest_login(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/appauthen/v1/smapp/app/experienceaccountlogin

        App: ``RequestApi.guestLogin`` → ``Observable<BaseEntityBo<LoginBo>>``
        """
        target = "/rest/neteco/appauthen/v1/smapp/app/experienceaccountlogin"
        return self._c.request("POST", target, params=None, json=body)

    def handle_defect_process(self, *, proc_id: Any = None, task_id: Any = None) -> Any:
        """POST /rest/pvms/web/defect/v1/proc

        App: ``RequestApi.handleDefectProcess`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/pvms/web/defect/v1/proc"
        query: list[tuple[str, Any]] = []
        _add(query, "procId", proc_id)
        _add(query, "taskId", task_id)
        return self._c.request("POST", target, params=query or None)

    def import_industry_sd_project(self, *, station_dn_id: Any = None, plan_id: Any = None) -> Any:
        """GET /rest/dp/pvms/station/v1/layout/layout-sync

        App: ``RequestApi.importIndustrySDProject`` → ``Observable<db7<Void>>``
        """
        target = "/rest/dp/pvms/station/v1/layout/layout-sync"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDnId", station_dn_id)
        _add(query, "planId", plan_id)
        return self._c.request("GET", target, params=query or None)

    def import_industry_sd_project_2(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/station/v1/layout/layout-sync

        App: ``RequestApi.importIndustrySDProject`` → ``Observable<db7<Void>>``
        """
        target = "/rest/dp/pvms/station/v1/layout/layout-sync"
        return self._c.request("POST", target, params=None, json=body)

    def installer_register(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/company/v1/selfregister

        App: ``RequestApi.installerRegister`` → ``Observable<BaseEntityBo>``
        """
        target = "/rest/pvms/web/company/v1/selfregister"
        return self._c.request("POST", target, params=None, json=body)

    def invite_again(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/config/domain/v3/power-station/create-user-by-invite

        App: ``RequestApi.inviteAgain`` → ``Observable<BaseEntityBo<Object>>``
        """
        target = "/rest/neteco/web/config/domain/v3/power-station/create-user-by-invite"
        return self._c.request("POST", target, params=None, json=body)

    def invite_user(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/organization/v2/users/invite-user-into-company

        App: ``RequestApi.inviteUser`` → ``Observable<BaseBeanBo>``

        Body ``CreateUserParam``: ``avatarId``, ``boundCompanyList``, ``boundStationList``, ``company``, ``description``, ``email``, ``nationCode``, ``password``, ``phone``, ``role``, ``userId``, ``userName``
        """
        target = "/rest/neteco/web/organization/v2/users/invite-user-into-company"
        return self._c.request("POST", target, params=None, json=body)

    def is_show_battery_signals(self, *, battery_dn: Any = None, module_id: Any = None) -> Any:
        """GET /rest/pvms/web/device/v1/is-show-battery-signals

        App: ``RequestApi.isShowBatterySignals`` → ``Observable<BaseEntityBo<BatterySignalShowBo>>``
        """
        target = "/rest/pvms/web/device/v1/is-show-battery-signals"
        query: list[tuple[str, Any]] = []
        _add(query, "batteryDn", battery_dn)
        _add(query, "moduleId", module_id)
        return self._c.request("GET", target, params=query or None)

    def load_backup_history(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvmswebservice/device/v1/hems/backup-history

        App: ``RequestApi.loadBackupHistory`` → ``Observable<BackupHistoryBean>``
        """
        target = "/rest/dp/pvmswebservice/device/v1/hems/backup-history"
        return self._c.request("POST", target, params=None, json=body)

    def load_web_view_url(self, url: str) -> Any:
        """GET <url>

        App: ``RequestApi.loadWebViewUrl`` → ``Observable<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = url
        return self._c.request("GET", target, params=None, raw=True)

    def login(self, url: str, *, body: Any = None) -> Any:
        """POST <url>

        App: ``RequestApi.login`` → ``Observable<BaseEntityBo<LoginBo>>``

        Body ``LoginConditionArg``: ``isNeedTwoVerify``, ``isRenew``, ``orgName``, ``refreshToken``, ``twoFactorAuthenticationCode``, ``userName``, ``value``, ``verifyCode``, ``grantType``, ``appClientId``
        """
        target = url
        return self._c.request("POST", target, params=None, json=body)

    def login_out(self, *, body: Any = None) -> Any:
        """DELETE /rest/neteco/appauthen/v1/smapp/app/token

        App: ``RequestApi.loginOut`` → ``Observable<BaseEntityBo<Object>>``
        """
        target = "/rest/neteco/appauthen/v1/smapp/app/token"
        return self._c.request("DELETE", target, params=None, json=body)

    def modify_language(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v1/datacenter/modifylanguagetype

        App: ``RequestApi.modifyLanguage`` → ``Observable<Object>``
        """
        target = "/rest/neteco/phoneapp/v1/datacenter/modifylanguagetype"
        return self._c.request("POST", target, params=None, json=body)

    def modify_pass_word(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v1/authenticate/v1/modifyuserpassword

        App: ``RequestApi.modifyPassWord`` → ``Observable<BaseEntityBo<ResetPassWordBean>>``
        """
        target = "/rest/neteco/phoneapp/v1/authenticate/v1/modifyuserpassword"
        return self._c.request("POST", target, params=None, json=body)

    def nmi(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/station/v1/extend/nmi

        App: ``RequestApi.nmi`` → ``Observable<BaseBeanBo>``

        Body ``BindNmi``: ``stationDn``, ``stationNMI``
        """
        target = "/rest/pvms/web/station/v1/extend/nmi"
        return self._c.request("POST", target, params=None, json=body)

    def operation_apply_admin_detail(self, *, body: Any = None) -> Any:
        """PUT /rest/dp/pvms/organization/v1/approval/role-change/application

        App: ``RequestApi.operationApplyAdminDetail`` → ``Observable<BaseResponse<Void>>``
        """
        target = "/rest/dp/pvms/organization/v1/approval/role-change/application"
        return self._c.request("PUT", target, params=None, json=body)

    def owner_invite_user(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/netecoorganizationservice/v2/users/owner/invite

        App: ``RequestApi.ownerInviteUser`` → ``Observable<ResultCodeBean>``
        """
        target = "/rest/dp/pvms/netecoorganizationservice/v2/users/owner/invite"
        return self._c.request("POST", target, params=None, json=body)

    def post_assign_task(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/inspect/v1/assigntask

        App: ``RequestApi.postAssignTask`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/pvms/web/inspect/v1/assigntask"
        return self._c.request("POST", target, params=None, json=body)

    def post_certification_no_remind(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/netecoorganizationservice/v1/company/certification-reminder

        App: ``RequestApi.postCertificationNoRemind`` → ``Observable<String>``
        """
        target = "/rest/dp/pvms/netecoorganizationservice/v1/company/certification-reminder"
        return self._c.request("POST", target, params=None, json=body)

    def post_task_completed(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """POST /rest/pvms/web/inspect/v1/task/complete

        App: ``RequestApi.postTaskCompleted`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/pvms/web/inspect/v1/task/complete"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("POST", target, params=query or None)

    def post_task_start(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/inspect/v1/assigntask

        App: ``RequestApi.postTaskStart`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/pvms/web/inspect/v1/assigntask"
        return self._c.request("POST", target, params=None, json=body)

    def pre_opinion_type(self, *, filter_scoring: Any = None) -> Any:
        """GET /rest/pvms/web/feedback/v1/feedback/opinion-type

        App: ``RequestApi.preOpinionType`` → ``Observable<BaseBeanBo<List<OpinionTypeBean>>>``
        """
        target = "/rest/pvms/web/feedback/v1/feedback/opinion-type"
        query: list[tuple[str, Any]] = []
        _add(query, "filterScoring", filter_scoring)
        return self._c.request("GET", target, params=query or None)

    def pre_verify(self, *, app_client_id: Any = None) -> Any:
        """GET /rest/neteco/appauthen/v1/smapp/app/verifycode/pre-verify

        App: ``RequestApi.preVerify`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/neteco/appauthen/v1/smapp/app/verifycode/pre-verify"
        query: list[tuple[str, Any]] = []
        _add(query, "appClientId", app_client_id)
        return self._c.request("GET", target, params=query or None)

    def put_marketing_push_operation(self, *, open: Any = None) -> Any:
        """PUT /rest/dp/pvms/dpoperation/v1/promotion/marketing-push/status

        App: ``RequestApi.putMarketingPushOperation`` → ``Observable<Map<String, Object>>``
        """
        target = "/rest/dp/pvms/dpoperation/v1/promotion/marketing-push/status"
        query: list[tuple[str, Any]] = []
        _add(query, "open", open)
        return self._c.request("PUT", target, params=query or None)

    def query_afci_state_query(self, *, station_dn: Any = None) -> Any:
        """POST /rest/dp/pvms/v2/fm/afci-state/query

        App: ``RequestApi.queryAFCIStateQuery`` → ``Observable<AFCIAlarmInfo>``
        """
        target = "/rest/dp/pvms/v2/fm/afci-state/query"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDn", station_dn)
        return self._c.request("POST", target, params=query or None)

    def query_agree_status(self) -> Any:
        """GET /rest/dp/pvms/privacy/v1/privacy-terms/agreed-status

        App: ``RequestApi.queryAgreeStatus`` → ``Observable<BaseBeanBo<AgreeStatusBo>>``
        """
        target = "/rest/dp/pvms/privacy/v1/privacy-terms/agreed-status"
        return self._c.request("GET", target, params=None)

    def query_ai_assistant_feature(self) -> Any:
        """GET /rest/dp/pvms/pvmsextwebservice/v1/ai-assistant/feature/toggle

        App: ``RequestApi.queryAiAssistantFeature`` → ``Observable<AiAssistantFeature>``
        """
        target = "/rest/dp/pvms/pvmsextwebservice/v1/ai-assistant/feature/toggle"
        return self._c.request("GET", target, params=None)

    def query_ai_assistant_functions(self) -> Any:
        """GET /rest/dp/pvms/pvmsextwebservice/v1/ai-assistant/functions

        App: ``RequestApi.queryAiAssistantFunctions`` → ``Observable<AiAssistantFunction>``
        """
        target = "/rest/dp/pvms/pvmsextwebservice/v1/ai-assistant/functions"
        return self._c.request("GET", target, params=None)

    def query_ai_assistant_user_toggle(self) -> Any:
        """GET /rest/dp/pvms/pvmsextwebservice/v1/ai-assistant/users/toggle

        App: ``RequestApi.queryAiAssistantUserToggle`` → ``Observable<AiAssistantUserToggle>``
        """
        target = "/rest/dp/pvms/pvmsextwebservice/v1/ai-assistant/users/toggle"
        return self._c.request("GET", target, params=None)

    def query_ai_energy_analysis(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/app/dpaiplugin/aifc/energyAnalysis/v1

        App: ``RequestApi.queryAIEnergyAnalysis`` → ``Observable<BaseBeanBo<AIEnergyAnalysisBo>>``

        Body ``AIEnergyAnalysisReq``: ``plantDn``, ``timeZone``, ``timeZoneStr``
        """
        target = "/rest/neteco/app/dpaiplugin/aifc/energyAnalysis/v1"
        return self._c.request("POST", target, params=None, json=body)

    def query_ai_energy_revenue_report(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/app/dpaiplugin/aifc/revenueReport/v1

        App: ``RequestApi.queryAIEnergyRevenueReport`` → ``Observable<BaseBeanBo<AIEnergyRevenueReportBo>>``

        Body ``AIEnergyRevenueReportReq``: ``plantDn``, ``queryTime``, ``queryType``, ``showNegativeRevenue``, ``timeZone``, ``timeZoneStr``
        """
        target = "/rest/neteco/app/dpaiplugin/aifc/revenueReport/v1"
        return self._c.request("POST", target, params=None, json=body)

    def query_ai_revenue(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/app/dpaiplugin/aifc/queryAiRevenue/v1

        App: ``RequestApi.queryAiRevenue`` → ``Observable<BaseBeanBo<AIEnergyRevenueBo>>``

        Body ``AIEnergyRevenueReq``: ``plantDn``, ``showNegativeRevenue``
        """
        target = "/rest/neteco/app/dpaiplugin/aifc/queryAiRevenue/v1"
        return self._c.request("POST", target, params=None, json=body)

    def query_alarm_clear_or_sure_progress(self, *, job_id: Any = None) -> Any:
        """GET /rest/neteco/phoneapp/v1/global/alarmOperationProgress

        App: ``RequestApi.queryAlarmClearOrSureProgress`` → ``Observable<BaseEntityBo<AlarmOperationProgressBo>>``
        """
        target = "/rest/neteco/phoneapp/v1/global/alarmOperationProgress"
        query: list[tuple[str, Any]] = []
        _add(query, "jobId", job_id)
        return self._c.request("GET", target, params=query or None)

    def query_alarm_count(self) -> Any:
        """GET /rest/pvms/fm/v1/statistic

        App: ``RequestApi.queryAlarmCount`` → ``Observable<BaseBeanBo<List<AlarmCountBo>>>``
        """
        target = "/rest/pvms/fm/v1/statistic"
        return self._c.request("GET", target, params=None)

    def query_alarm_new_list(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/fm/v1/query

        App: ``RequestApi.queryAlarmNewList`` → ``Observable<BaseEntityBo<AlarmNewBaseEntity>>``

        Body ``AlarmNewQuestParam``: ``alarmName``, ``companyDn``, ``csns``, ``dataType``, ``domainType``, ``meName``, ``nativeMeDn``, ``nativeMoDn``, ``occurUTC``, ``pageNo``, ``pageSize``, ``severity``
        """
        target = "/rest/pvms/fm/v1/query"
        return self._c.request("POST", target, params=None, json=body)

    def query_alarm_video_list(self, url: str, *, body: Any = None) -> Any:
        """POST <url>

        App: ``RequestApi.queryAlarmVideoList`` → ``Observable<BaseBeanBo<AlarmVideoListBo<AlarmVideoDetailBo>>>``
        """
        target = url
        return self._c.request("POST", target, params=None, json=body)

    def query_apk_update_info(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/publicapp/v1/query-app-version

        App: ``RequestApi.queryApkUpdateInfo`` → ``Observable<BaseBeanBo<UpdateApkInfo>>``
        """
        target = "/rest/pvms/web/publicapp/v1/query-app-version"
        return self._c.request("POST", target, params=None, json=body)

    def query_app_common_config(self) -> Any:
        """GET /rest/dp/pvms/device/v1/app/config

        App: ``RequestApi.queryAppCommonConfig`` → ``Observable<List<AppCommonConfigItem>>``
        """
        target = "/rest/dp/pvms/device/v1/app/config"
        return self._c.request("GET", target, params=None)

    def query_app_url(self) -> Any:
        """GET /rest/pvms/web/app/v1/query-app-url

        App: ``RequestApi.queryAppUrl`` → ``Observable<BaseBeanBo<AppUrlInfoBo>>``
        """
        target = "/rest/pvms/web/app/v1/query-app-url"
        return self._c.request("GET", target, params=None)

    def query_area_preview_layout(self, *, plan_id: Any = None, area_id: Any = None) -> Any:
        """GET /rest/dp/pvms/station/v1/layout/layout-pv

        App: ``RequestApi.queryAreaPreviewLayout`` → ``Observable<PlanLayoutVo>``
        """
        target = "/rest/dp/pvms/station/v1/layout/layout-pv"
        query: list[tuple[str, Any]] = []
        _add(query, "planId", plan_id)
        _add(query, "areaId", area_id)
        return self._c.request("GET", target, params=query or None)

    def query_asset_statistics(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/station/v1/asset-statistics

        App: ``RequestApi.queryAssetStatistics`` → ``Observable<ChargeHostStatisticsBo>``
        """
        target = "/rest/pvms/station/v1/asset-statistics"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_auth_session(self, *, app_id: Any = None, body: Any = None) -> Any:
        """POST /rest/dp/uidm/oauthf/v1/authorize/session

        App: ``RequestApi.queryAuthSession`` → ``Observable<AuthTokenInfoBean>``
        """
        target = "/rest/dp/uidm/oauthf/v1/authorize/session"
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("POST", target, params=None, json=body, headers=hdrs or None)

    def query_authentication_code(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/appauthen/v1/smapp/app/twofactorauthentication

        App: ``RequestApi.queryAuthenticationCode`` → ``Observable<BaseEntityBo<TwoFactorAuthBo>>``
        """
        target = "/rest/neteco/appauthen/v1/smapp/app/twofactorauthentication"
        return self._c.request("POST", target, params=None, json=body)

    def query_battery_protocol(self) -> Any:
        """GET /rest/dp/pvms/device/activation/v1/battery-security-protocol

        App: ``RequestApi.queryBatteryProtocol`` → ``Observable<BatteryProtocolBo>``
        """
        target = "/rest/dp/pvms/device/activation/v1/battery-security-protocol"
        return self._c.request("GET", target, params=None)

    def query_brand_config(self) -> Any:
        """GET /rest/dp/pvms/pvmswebservice/v1/configcenter/oem

        App: ``RequestApi.queryBrandConfig`` → ``Observable<BrandInfoBo>``
        """
        target = "/rest/dp/pvms/pvmswebservice/v1/configcenter/oem"
        return self._c.request("GET", target, params=None)

    def query_business_income(self, *, station_dn: Any = None) -> Any:
        """GET /rest/pvms/web/station/v1/overview/business-income-station

        App: ``RequestApi.queryBusinessIncome`` → ``Observable<Map<String, Object>>``
        """
        target = "/rest/pvms/web/station/v1/overview/business-income-station"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDn", station_dn)
        return self._c.request("GET", target, params=query or None)

    def query_cell_key_data(self, *, esm_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/business/v2/container/cell-key-data

        App: ``RequestApi.queryCellKeyData`` → ``Observable<List<CellKeyData>>``
        """
        target = "/rest/dp/pvms/business/v2/container/cell-key-data"
        query: list[tuple[str, Any]] = []
        _add(query, "esmDn", esm_dn)
        return self._c.request("GET", target, params=query or None)

    def query_child_device_list(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/config/device/v1/children-list

        App: ``RequestApi.queryChildDeviceList`` → ``Observable<BaseBeanBo<List<DeviceListItemBo>>>``
        """
        target = "/rest/neteco/web/config/device/v1/children-list"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_collected_user_info(self, *, saas_type: Any = None, collection_type: Any = None) -> Any:
        """GET /rest/dpcloud/privacy/v1/collection

        App: ``RequestApi.queryCollectedUserInfo`` → ``Observable<List<CollectedInfoBean>>``
        """
        target = "/rest/dpcloud/privacy/v1/collection"
        query: list[tuple[str, Any]] = []
        _add(query, "saasType", saas_type)
        _add(query, "collectionType", collection_type)
        return self._c.request("GET", target, params=query or None)

    def query_community_company_info(self, *, register_company_id: Any = None) -> Any:
        """POST /rest/dp/organization/v2/company/get-community-company-info

        App: ``RequestApi.queryCommunityCompanyInfo`` → ``Observable<CommunityCompanyInfoBo>``
        """
        target = "/rest/dp/organization/v2/company/get-community-company-info"
        query: list[tuple[str, Any]] = []
        _add(query, "registerCompanyId", register_company_id)
        return self._c.request("POST", target, params=query or None)

    def query_community_link(self) -> Any:
        """GET /rest/dp/pvms/netecoorganizationservice/v1/users/community-links

        App: ``RequestApi.queryCommunityLink`` → ``Observable<HashMap<String, String>>``
        """
        target = "/rest/dp/pvms/netecoorganizationservice/v1/users/community-links"
        return self._c.request("GET", target, params=None)

    def query_company_by_dn(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/organization/v2/company

        App: ``RequestApi.queryCompanyByDn`` → ``Observable<BaseBeanBo<CompanyInfoBo>>``
        """
        target = "/rest/neteco/web/organization/v2/company"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_company_plant_price(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/config/domain/v1/default-price/query-price

        App: ``RequestApi.queryCompanyPlantPrice`` → ``Observable<BaseEntityBo<Map<String, ConfigValueBo>>>``
        """
        target = "/rest/neteco/web/config/domain/v1/default-price/query-price"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_company_share_station(self, *, station_dn: Any = None) -> Any:
        """GET /rest/pvms/web/sharestation/v1/query-company-by-station

        App: ``RequestApi.queryCompanyShareStation`` → ``Observable<BaseBeanBo<ShareCompanyBo>>``
        """
        target = "/rest/pvms/web/sharestation/v1/query-company-by-station"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDn", station_dn)
        return self._c.request("GET", target, params=query or None)

    def query_company_tree_data(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/organization/v2/tree

        App: ``RequestApi.queryCompanyTreeData`` → ``Observable<List<TreeNodeBean>>``
        """
        target = "/rest/neteco/web/organization/v2/tree"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_company_tree_user_data(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/organization/v2/tree/select-station

        App: ``RequestApi.queryCompanyTreeUserData`` → ``Observable<List<TreeNodeBean>>``
        """
        target = "/rest/neteco/web/organization/v2/tree/select-station"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_component_diagnosis_task_list(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/component-diagnosis/v1/task/task-list

        App: ``RequestApi.queryComponentDiagnosisTaskList`` → ``Observable<DiagnosisTaskResult>``

        Body ``ComponentDiagnosisQueryArg``: ``createTime``, ``diagnosisRes``, ``pageNum``, ``pageSize``, ``sortBy``, ``sortField``, ``stationDn``, ``stationName``, ``taskName``, ``taskStatus``, ``taskStatusList``, ``userId``, ``userName``
        """
        target = "/rest/dp/pvms/component-diagnosis/v1/task/task-list"
        return self._c.request("POST", target, params=None, json=body)

    def query_config_signal(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/config/device/v1/config/config-signal

        App: ``RequestApi.queryConfigSignal`` → ``Observable<BaseEntityBo<List<ConfigSignalBo>>>``
        """
        target = "/rest/neteco/config/device/v1/config/config-signal"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_control_signal(self, *, dn: Any = None) -> Any:
        """GET /rest/neteco/config/v1/monitor/config/base-control-signal

        App: ``RequestApi.queryControlSignal`` → ``Observable<BaseEntityBo<List<ControlSignalBo>>>``
        """
        target = "/rest/neteco/config/v1/monitor/config/base-control-signal"
        query: list[tuple[str, Any]] = []
        _add(query, "dn", dn)
        return self._c.request("GET", target, params=query or None)

    def query_copyright_duration(self) -> Any:
        """GET /rest/pvms/security/v1/config/copyright-duration

        App: ``RequestApi.queryCopyrightDuration`` → ``Observable<BaseBeanBo<ReplyInfoMessage>>``
        """
        target = "/rest/pvms/security/v1/config/copyright-duration"
        return self._c.request("GET", target, params=None)

    def query_defect(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """POST /rest/pvms/web/defect/v1/querydefect

        App: ``RequestApi.queryDefect`` → ``Observable<BaseBeanBo<BaseBeanBo<DefectInfoBean>>>``
        """
        target = "/rest/pvms/web/defect/v1/querydefect"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("POST", target, params=query or None)

    def query_defect_state(self) -> Any:
        """GET /rest/pvms/web/defect/v1/state

        App: ``RequestApi.queryDefectState`` → ``Observable<BaseBeanBo<DefectNumbers>>``
        """
        target = "/rest/pvms/web/defect/v1/state"
        return self._c.request("GET", target, params=None)

    def query_defect_update_task(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/imodbus/v1/upgrade-management/support-defect-upgrade

        App: ``RequestApi.queryDefectUpdateTask`` → ``Observable<BaseAutoUpgradeBean<List<AutoUpgradeDataBo>>>``
        """
        target = "/rest/neteco/web/imodbus/v1/upgrade-management/support-defect-upgrade"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_defect_update_task_install(self, *, app_id: Any = None, zone_id: Any = None, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/devmgr/dlc/v1/upgrade/async/auth/domains

        App: ``RequestApi.queryDefectUpdateTaskInstall`` → ``Observable<DeviceUpgradeBo>``
        """
        target = "/rest/dp/devmgr/dlc/v1/upgrade/async/auth/domains"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        if zone_id is not None:
            hdrs["zone-id"] = str(zone_id)
        return self._c.request("GET", target, params=query or None, headers=hdrs or None)

    def query_defect_workflow_list_tasks(self, *, proc_id: Any = None) -> Any:
        """GET /rest/pvms/web/defect/v1/listTasks

        App: ``RequestApi.queryDefectWorkflowListTasks`` → ``Observable<BaseBeanBo<DefectWorkFlowDataBean>>``
        """
        target = "/rest/pvms/web/defect/v1/listTasks"
        query: list[tuple[str, Any]] = []
        _add(query, "procId", proc_id)
        return self._c.request("GET", target, params=query or None)

    def query_device_access_info(self) -> Any:
        """GET /rest/dp/pvms/pvmswebservice/v1/configcenter/notify-info

        App: ``RequestApi.queryDeviceAccessInfo`` → ``Observable<DeviceDataAccessBean>``
        """
        target = "/rest/dp/pvms/pvmswebservice/v1/configcenter/notify-info"
        return self._c.request("GET", target, params=None)

    def query_device_alarm_detail(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/phoneapp/v1/global/alarm/app-alarm-details

        App: ``RequestApi.queryDeviceAlarmDetail`` → ``Observable<BaseEntityBo<AlarmDetailBo>>``
        """
        target = "/rest/neteco/phoneapp/v1/global/alarm/app-alarm-details"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_device_alarm_history_list(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v1/global/alarm/app-alarm-list

        App: ``RequestApi.queryDeviceAlarmHistoryList`` → ``Observable<BaseEntityBo<BaseAlarmPageBo<DeviceAlarmBo>>>``

        Body ``AlarmConditionParam``: ``alarmName``, ``alarmSN``, ``appVersion``, ``cleared``, ``endTime``, ``fdn``, ``flag``, ``isAck``, ``onlySitesAndNets``, ``pageCount``, ``pageNum``, ``requestType``, ``severity``, ``siteName``, ``startTime``
        """
        target = "/rest/neteco/phoneapp/v1/global/alarm/app-alarm-list"
        return self._c.request("POST", target, params=None, json=body)

    def query_device_alarm_list(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v1/global/alarm/app-alarm-list

        App: ``RequestApi.queryDeviceAlarmList`` → ``Observable<BaseEntityBo<BaseAlarmPageBo<DeviceAlarmBo>>>``

        Body ``AlarmConditionParam``: ``alarmName``, ``alarmSN``, ``appVersion``, ``cleared``, ``endTime``, ``fdn``, ``flag``, ``isAck``, ``onlySitesAndNets``, ``pageCount``, ``pageNum``, ``requestType``, ``severity``, ``siteName``, ``startTime``
        """
        target = "/rest/neteco/phoneapp/v1/global/alarm/app-alarm-list"
        return self._c.request("POST", target, params=None, json=body)

    def query_device_bind_status(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/imodbus/v1/sunshine/verify-device

        App: ``RequestApi.queryDeviceBindStatus`` → ``Observable<VerifyDeviceBo>``
        """
        target = "/rest/neteco/web/imodbus/v1/sunshine/verify-device"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_device_delete_enable(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/device/v1/migrate/data/emma/can-delete

        App: ``RequestApi.queryDeviceDeleteEnable`` → ``Observable<EmmaRemodelDeviceBo>``
        """
        target = "/rest/dp/pvms/device/v1/migrate/data/emma/can-delete"
        return self._c.request("POST", target, params=None, json=body)

    def query_device_detail_info(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/config/device/v1/config/moc-config-signal

        App: ``RequestApi.queryDeviceDetailInfo`` → ``Observable<BaseEntityBo<List<ConfigSignalDisplayListItemBean>>>``
        """
        target = "/rest/neteco/config/device/v1/config/moc-config-signal"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_device_history_data(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/device/v1/device-history-data

        App: ``RequestApi.queryDeviceHistoryData`` → ``Observable<BaseBeanBo<Map<String, DeviceHistoryDataBo>>>``
        """
        target = "/rest/pvms/web/device/v1/device-history-data"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_device_info(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/device/v1/mo-base-info

        App: ``RequestApi.queryDeviceInfo`` → ``Observable<BaseEntityBo<String>>``
        """
        target = "/rest/pvms/web/device/v1/mo-base-info"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_device_list(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/config/device/v1/device-list

        App: ``RequestApi.queryDeviceList`` → ``Observable<BaseEntityBo<List<DeviceListItemBo>>>``
        """
        target = "/rest/neteco/web/config/device/v1/device-list"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_device_property(self, *, dn: Any = None, signal_id_list: Any = None, form: dict[str, Any] | None = None) -> Any:
        """POST /rest/neteco/web/displacement/v1/device-property-query

        App: ``RequestApi.queryDeviceProperty`` → ``Observable<BaseEntityBo<DevicePropertyBo>>``
        """
        target = "/rest/neteco/web/displacement/v1/device-property-query"
        data: dict[str, Any] = dict(form or {})
        if dn is not None:
            data["dn"] = dn
        if signal_id_list is not None:
            data["signalIdList"] = signal_id_list
        return self._c.request("POST", target, params=None, data=data or None)

    def query_device_real_info(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/device/v1/device-signals

        App: ``RequestApi.queryDeviceRealInfo`` → ``Observable<BaseBeanBo<List<DeviceRealTimeInfoBo>>>``
        """
        target = "/rest/pvms/web/device/v1/device-signals"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_device_real_kpi(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/device/v1/device-real-kpi

        App: ``RequestApi.queryDeviceRealKpi`` → ``Observable<BaseBeanBo<DeviceRealInfoBo>>``
        """
        target = "/rest/pvms/web/device/v1/device-real-kpi"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_device_realtime_data(self, *, device_dn: Any = None, display_access_model: Any = None) -> Any:
        """GET /rest/pvms/web/device/v1/device-realtime-data

        App: ``RequestApi.queryDeviceRealtimeData`` → ``Observable<BaseBeanBo<List<DeviceRealTimeDataGroup>>>``
        """
        target = "/rest/pvms/web/device/v1/device-realtime-data"
        query: list[tuple[str, Any]] = []
        _add(query, "deviceDn", device_dn)
        _add(query, "displayAccessModel", display_access_model)
        return self._c.request("GET", target, params=query or None)

    def query_device_sample_data(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/station/v1/layout/device-sampling-data

        App: ``RequestApi.queryDeviceSampleData`` → ``Observable<BaseBeanBo<List<DeviceSamplingData>>>``
        """
        target = "/rest/pvms/web/station/v1/layout/device-sampling-data"
        return self._c.request("POST", target, params=None, json=body)

    def query_device_statistics_signal(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/device/v1/device-statistics-signal

        App: ``RequestApi.queryDeviceStatisticsSignal`` → ``Observable<BaseBeanBo<StatisticsSignalsBo>>``
        """
        target = "/rest/pvms/web/device/v1/device-statistics-signal"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_device_type_list(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/config/device/v1/device-moc-type

        App: ``RequestApi.queryDeviceTypeList`` → ``Observable<BaseEntityBo<List<DeviceTypeBo>>>``
        """
        target = "/rest/neteco/web/config/device/v1/device-moc-type"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_disclaimer_status(self, *, disclaimer: Any = None) -> Any:
        """GET /rest/pvms/web/privacy/v1/privacy/has-agreed

        App: ``RequestApi.queryDisclaimerStatus`` → ``Observable<BaseBeanBo<Boolean>>``
        """
        target = "/rest/pvms/web/privacy/v1/privacy/has-agreed"
        query: list[tuple[str, Any]] = []
        _add(query, "disclaimer", disclaimer)
        return self._c.request("GET", target, params=query or None)

    def query_dongle_sim_info(self, *, dn: Any = None) -> Any:
        """GET /rest/dp/pvms/pvmsextwebservice/v1/simcard/trafficrecharge/detail

        App: ``RequestApi.queryDongleSimInfo`` → ``Observable<DongleSimInfo>``
        """
        target = "/rest/dp/pvms/pvmsextwebservice/v1/simcard/trafficrecharge/detail"
        query: list[tuple[str, Any]] = []
        _add(query, "dn", dn)
        return self._c.request("GET", target, params=query or None)

    def query_dp_config_feature(self, *, app_id: Any = None, zone_id: Any = None) -> Any:
        """GET /rest/dp/iotdm/lifecycle/v1/swm/config/info

        App: ``RequestApi.queryDpConfigFeature`` → ``Observable<DpSupportBean>``
        """
        target = "/rest/dp/iotdm/lifecycle/v1/swm/config/info"
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        if zone_id is not None:
            hdrs["zone-id"] = str(zone_id)
        return self._c.request("GET", target, params=None, headers=hdrs or None)

    def query_dp_ne_log_info(self, *, instance_id: Any = None, zone_id: Any = None, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/devmgr/nelog/v1/log/device/types

        App: ``RequestApi.queryDpNeLogInfo`` → ``Observable<DeviceLogResponse>``
        """
        target = "/rest/dp/devmgr/nelog/v1/log/device/types"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        hdrs: dict[str, str] = {}
        if instance_id is not None:
            hdrs["instance-id"] = str(instance_id)
        if zone_id is not None:
            hdrs["zone-id"] = str(zone_id)
        return self._c.request("GET", target, params=query or None, headers=hdrs or None)

    def query_dp_switch_state(self, *, instance_id: Any = None, zone_id: Any = None) -> Any:
        """GET /rest/dp/iotdm/web/nelog/v1/switch-state

        App: ``RequestApi.queryDpSwitchState`` → ``Observable<List<SwitchStateBean>>``
        """
        target = "/rest/dp/iotdm/web/nelog/v1/switch-state"
        hdrs: dict[str, str] = {}
        if instance_id is not None:
            hdrs["instance-id"] = str(instance_id)
        if zone_id is not None:
            hdrs["zone-id"] = str(zone_id)
        return self._c.request("GET", target, params=None, headers=hdrs or None)

    def query_dpa_sign_info(self, *, company_dn: Any = None) -> Any:
        """GET rest/dp/pvms/pvmsextwebservice/v1/dpa/contract/signinfo

        App: ``RequestApi.queryDpaSignInfo`` → ``Observable<DPASignInfo>``
        """
        target = "rest/dp/pvms/pvmsextwebservice/v1/dpa/contract/signinfo"
        query: list[tuple[str, Any]] = []
        _add(query, "companyDn", company_dn)
        return self._c.request("GET", target, params=query or None)

    def query_electric_price_chart_info(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/elecpriceservice/v1/tariff/app/day-detail

        App: ``RequestApi.queryElectricPriceChartInfo`` → ``Observable<StationTariffCurve>``
        """
        target = "/rest/dp/elecpriceservice/v1/tariff/app/day-detail"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_emma_revenue_status(self, *, plant_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/dpaiplugin/v2/aifc/app/query-god-revenue

        App: ``RequestApi.queryEmmaRevenueStatus`` → ``Observable<BaseEntityBo<AiEnergyStatusResult>>``
        """
        target = "/rest/dp/pvms/dpaiplugin/v2/aifc/app/query-god-revenue"
        query: list[tuple[str, Any]] = []
        _add(query, "plantDn", plant_dn)
        return self._c.request("GET", target, params=query or None)

    def query_emma_status_industry(self, *, plant_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/dpaiplugin/v2/aifc/app/self-activation/pre-statement

        App: ``RequestApi.queryEmmaStatusIndustry`` → ``Observable<BaseBeanBo<AiEnergyStatusIndustryBo>>``
        """
        target = "/rest/dp/pvms/dpaiplugin/v2/aifc/app/self-activation/pre-statement"
        query: list[tuple[str, Any]] = []
        _add(query, "plantDn", plant_dn)
        return self._c.request("GET", target, params=query or None)

    def query_energy_base_info(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/device/v1/get-battery-type

        App: ``RequestApi.queryEnergyBaseInfo`` → ``Observable<BaseBeanBo<EnergyBaseInfoBo>>``
        """
        target = "/rest/pvms/web/device/v1/get-battery-type"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_energy_store_is_show_soh(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/device/v1/is-show-soh-status

        App: ``RequestApi.queryEnergyStoreIsShowSoh`` → ``Observable<BaseEntityBo<Boolean>>``
        """
        target = "/rest/pvms/web/device/v1/is-show-soh-status"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_energy_store_unit_info(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/device/v1/query-battery-dc

        App: ``RequestApi.queryEnergyStoreUnitInfo`` → ``Observable<BaseEntityBo<List<EnergyStoreUnitBaseInfoBo>>>``
        """
        target = "/rest/pvms/web/device/v1/query-battery-dc"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_esm_list(self, *, ess_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/business/v2/container/esm-list

        App: ``RequestApi.queryEsmList`` → ``Observable<List<EsmListItem>>``
        """
        target = "/rest/dp/pvms/business/v2/container/esm-list"
        query: list[tuple[str, Any]] = []
        _add(query, "essDn", ess_dn)
        return self._c.request("GET", target, params=query or None)

    def query_feature_list(self) -> Any:
        """GET /rest/pvms/web/app/v1/query-features

        App: ``RequestApi.queryFeatureList`` → ``Observable<BaseBeanBo<List<FeatureNameBo>>>``
        """
        target = "/rest/pvms/web/app/v1/query-features"
        return self._c.request("GET", target, params=None)

    def query_guest_account(self) -> Any:
        """GET /rest/pvms/web/demouser/v1/check-guest

        App: ``RequestApi.queryGuestAccount`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/pvms/web/demouser/v1/check-guest"
        return self._c.request("GET", target, params=None)

    def query_has_annual_report(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/annualreport/v1/annualreport/has-annualreport

        App: ``RequestApi.queryHasAnnualReport`` → ``Observable<ReportData>``
        """
        target = "/rest/dp/pvms/annualreport/v1/annualreport/has-annualreport"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_home_station_equivalent_hour(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/station/equivalent-utilization-hours

        App: ``RequestApi.queryHomeStationEquivalentHour`` → ``Observable<BaseBeanBo<List<StationListItemBo>>>``
        """
        target = "/rest/pvms/web/station/v1/station/equivalent-utilization-hours"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_home_station_poverty_complete(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/station/poverty-complete-count

        App: ``RequestApi.queryHomeStationPovertyComplete`` → ``Observable<BaseBeanBo<StationPovertyCompleteBo>>``
        """
        target = "/rest/pvms/web/station/v1/station/poverty-complete-count"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_home_station_real_kpi(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/station/total-real-kpi

        App: ``RequestApi.queryHomeStationRealKpi`` → ``Observable<BaseBeanBo<StationHomeRealKpiBo>>``
        """
        target = "/rest/pvms/web/station/v1/station/total-real-kpi"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_home_station_social_contribution(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/station/social-contribution

        App: ``RequestApi.queryHomeStationSocialContribution`` → ``Observable<BaseBeanBo<StationContributionBean>>``
        """
        target = "/rest/pvms/web/station/v1/station/social-contribution"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_home_station_status_count(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/station/station-status-count

        App: ``RequestApi.queryHomeStationStatusCount`` → ``Observable<BaseBeanBo<StationStatusCountBo>>``
        """
        target = "/rest/pvms/web/station/v1/station/station-status-count"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_inv_and_opt(self, *, station_dn_id: Any = None, page_no: Any = None, page_size: Any = None) -> Any:
        """GET /rest/dp/pvms/station/v1/layout/inverter-optimizer-info

        App: ``RequestApi.queryInvAndOpt`` → ``Observable<LayoutInvAndOptList>``
        """
        target = "/rest/dp/pvms/station/v1/layout/inverter-optimizer-info"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDnId", station_dn_id)
        _add(query, "pageNo", page_no)
        _add(query, "pageSize", page_size)
        return self._c.request("GET", target, params=query or None)

    def query_is_japan(self) -> Any:
        """GET /rest/pvmswebservice/security/v1/config/japan-privacy-enable

        App: ``RequestApi.queryIsJapan`` → ``Observable<String>``
        """
        target = "/rest/pvmswebservice/security/v1/config/japan-privacy-enable"
        return self._c.request("GET", target, params=None)

    def query_layout_device_tree(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/layout/device-tree

        App: ``RequestApi.queryLayoutDeviceTree`` → ``Observable<BaseBeanBo<List<List<StationLogicLayoutBo>>>>``
        """
        target = "/rest/pvms/web/station/v1/layout/device-tree"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_layout_device_tree_page(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/station/v1/layout/device-tree-page

        App: ``RequestApi.queryLayoutDeviceTreePage`` → ``Observable<BaseBeanBo<DeviceTreeParent>>``
        """
        target = "/rest/pvms/web/station/v1/layout/device-tree-page"
        return self._c.request("POST", target, params=None, json=body)

    def query_layout_generation(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/station/v1/layout/layout-generation

        App: ``RequestApi.queryLayoutGeneration`` → ``Observable<StationPhysicsGenerationResultBo>``

        Body ``StationPhysicsGenerationRequestBo``: ``isPreview``, ``overviewUpdateModel``, ``planId``, ``sheetNO``, ``sheetName``, ``stationDn``
        """
        target = "/rest/dp/pvms/station/v1/layout/layout-generation"
        return self._c.request("POST", target, params=None, json=body)

    def query_layout_plan_scheme(self, *, name: Any = None, page_num: Any = None, page_size: Any = None, dn_id: Any = None, show_building_plan: Any = None) -> Any:
        """GET /rest/dp/pvms/station/v1/layout/layout-plan-scheme

        App: ``RequestApi.queryLayoutPlanScheme`` → ``Observable<StationPhysicsPlanResultBo>``
        """
        target = "/rest/dp/pvms/station/v1/layout/layout-plan-scheme"
        query: list[tuple[str, Any]] = []
        _add(query, "name", name)
        _add(query, "pageNum", page_num)
        _add(query, "pageSize", page_size)
        _add(query, "dnId", dn_id)
        _add(query, "showBuildingPlan", show_building_plan)
        return self._c.request("GET", target, params=query or None)

    def query_live_data_subscribe(self, *, domain_dn: Any = None, feature_id: Any = None) -> Any:
        """GET /rest/dp/pvms/livedata/v1/subscribe

        App: ``RequestApi.queryLiveDataSubscribe`` → ``Observable<LiveDataQueryBo>``
        """
        target = "/rest/dp/pvms/livedata/v1/subscribe"
        query: list[tuple[str, Any]] = []
        _add(query, "domainDn", domain_dn)
        _add(query, "featureId", feature_id)
        return self._c.request("GET", target, params=query or None)

    def query_live_data_support(self, *, domain_dn: Any = None, feature_id: Any = None) -> Any:
        """GET /rest/dp/pvms/livedata/v1/support

        App: ``RequestApi.queryLiveDataSupport`` → ``Observable<Boolean>``
        """
        target = "/rest/dp/pvms/livedata/v1/support"
        query: list[tuple[str, Any]] = []
        _add(query, "domainDn", domain_dn)
        _add(query, "featureId", feature_id)
        return self._c.request("GET", target, params=query or None)

    def query_login_user_email_phone(self, *, is_anon: Any = None) -> Any:
        """GET /rest/plat/smapp/v1/users/user/contact

        App: ``RequestApi.queryLoginUserEmailPhone`` → ``Observable<EmailPhoneInfoBean>``
        """
        target = "/rest/plat/smapp/v1/users/user/contact"
        query: list[tuple[str, Any]] = []
        _add(query, "isAnon", is_anon)
        return self._c.request("GET", target, params=query or None)

    def query_login_user_info(self) -> Any:
        """GET /rest/neteco/phoneapp/v1/datacenter/getuserdetailinfo

        App: ``RequestApi.queryLoginUserInfo`` → ``Observable<UserInfoBo>``
        """
        target = "/rest/neteco/phoneapp/v1/datacenter/getuserdetailinfo"
        return self._c.request("GET", target, params=None)

    def query_login_user_info_v2(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/dporganizationwebsite/v2/users/query-info

        App: ``RequestApi.queryLoginUserInfoV2`` → ``Observable<UserInfoBo>``
        """
        target = "/rest/dp/pvms/dporganizationwebsite/v2/users/query-info"
        return self._c.request("POST", target, params=None, json=body)

    def query_maintenance_user(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """POST /rest/pvms/web/appuser/v1/getonlineuser

        App: ``RequestApi.queryMaintenanceUser`` → ``Observable<BaseBeanBo<MaintenanceUserBo>>``
        """
        target = "/rest/pvms/web/appuser/v1/getonlineuser"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("POST", target, params=query or None)

    def query_message_count(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/systemnote/v1/systemnoteall/noreadnote

        App: ``RequestApi.queryMessageCount`` → ``Observable<BaseBeanBo<MessageCountBo>>``
        """
        target = "/rest/pvms/web/systemnote/v1/systemnoteall/noreadnote"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_migrate_plant_list(self, *, plant_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/netecoorganizationservice/v2/migrate/owner/plant-list

        App: ``RequestApi.queryMigratePlantList`` → ``Observable<BaseEntityBo<List<PendingTaskBean>>>``
        """
        target = "/rest/dp/pvms/netecoorganizationservice/v2/migrate/owner/plant-list"
        query: list[tuple[str, Any]] = []
        _add(query, "plantDn", plant_dn)
        return self._c.request("GET", target, params=query or None)

    def query_moc_config_signal(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/config/device/v1/config/query-moc-config-signal

        App: ``RequestApi.queryMocConfigSignal`` → ``Observable<BaseEntityBo<List<ConfigSignalDisplayListItemBean>>>``
        """
        target = "/rest/neteco/web/config/device/v1/config/query-moc-config-signal"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_negative_price(self, *, plant_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/dpaiplugin/v1/aifc/negative-rate/app/status

        App: ``RequestApi.queryNegativePrice`` → ``Observable<BaseBeanBo<NegativePriceState>>``
        """
        target = "/rest/dp/pvms/dpaiplugin/v1/aifc/negative-rate/app/status"
        query: list[tuple[str, Any]] = []
        _add(query, "plantDn", plant_dn)
        return self._c.request("GET", target, params=query or None)

    def query_nmi(self, *, station_dn: Any = None) -> Any:
        """GET /rest/pvms/web/station/v1/extend/nmi

        App: ``RequestApi.queryNmi`` → ``Observable<BaseBeanBo<BindNmi>>``
        """
        target = "/rest/pvms/web/station/v1/extend/nmi"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDn", station_dn)
        return self._c.request("GET", target, params=query or None)

    def query_notification(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/systemnote/v1/systemnoteall/usernotes

        App: ``RequestApi.queryNotification`` → ``Observable<BaseBeanBo<PageBaseEntity<UserMessageBo>>>``
        """
        target = "/rest/pvms/web/systemnote/v1/systemnoteall/usernotes"
        return self._c.request("POST", target, params=None, json=body)

    def query_one_station_real_kpi(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/overview/station-real-kpi

        App: ``RequestApi.queryOneStationRealKpi`` → ``Observable<BaseBeanBo<StationRealKpiBean>>``
        """
        target = "/rest/pvms/web/station/v1/overview/station-real-kpi"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_optimizer_history_data(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/device/v1/batch-device-history-data

        App: ``RequestApi.queryOptimizerHistoryData`` → ``Observable<BaseBeanBo<Map<String, Map<String, DeviceHistoryDataBo>>>>``
        """
        target = "/rest/pvms/web/device/v1/batch-device-history-data"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_optimizer_info(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/layout/optimizer-info

        App: ``RequestApi.queryOptimizerInfo`` → ``Observable<BaseBeanBo<List<OptimizerInfoBo>>>``
        """
        target = "/rest/pvms/web/station/v1/layout/optimizer-info"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_permission(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/dporganizationwebsite/v1/msp/options-auth

        App: ``RequestApi.queryPermission`` → ``Observable<BaseBeanBo<Void>>``

        Body ``OptionAuth``: ``options``, ``resources``
        """
        target = "/rest/dp/pvms/dporganizationwebsite/v1/msp/options-auth"
        return self._c.request("POST", target, params=None, json=body)

    def query_phone_feature_list(self, *, router: Any = None) -> Any:
        """GET /rest/neteco/phoneapp/v2/common/commoner

        App: ``RequestApi.queryPhoneFeatureList`` → ``Observable<BaseBeanBo<List<FeatureNameBo>>>``
        """
        target = "/rest/neteco/phoneapp/v2/common/commoner"
        query: list[tuple[str, Any]] = []
        _add(query, "router", router)
        return self._c.request("GET", target, params=query or None)

    def query_pile_charge_power(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/homemgr/station/v1/overview/energy-balance

        App: ``RequestApi.queryPileChargePower`` → ``Observable<BaseBeanBo<StationEnergyManageBean>>``
        """
        target = "/rest/neteco/web/homemgr/station/v1/overview/energy-balance"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_plant_mode(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/station/v1/station/pv-es-mode

        App: ``RequestApi.queryPlantMode`` → ``Observable<BaseBeanBo<Map<String, PlantModeInfoBo>>>``
        """
        target = "/rest/pvms/web/station/v1/station/pv-es-mode"
        return self._c.request("POST", target, params=None, json=body)

    def query_plant_price_feature(self, dn: str, *, tags: Any = None, tags_2: Any = None, app_id: Any = None) -> Any:
        """GET /rest/dp/elecpriceservice/v1/tariff-management/stations/{dn}/feature

        App: ``RequestApi.queryPlantPriceFeature`` → ``Observable<List<PriceSupportStatus>>``
        """
        target = "/rest/dp/elecpriceservice/v1/tariff-management/stations/{dn}/feature"
        target = target.replace("{dn}", quote(str(dn), safe=""))
        query: list[tuple[str, Any]] = []
        _add(query, "tags", tags)
        _add(query, "tags", tags_2)
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("GET", target, params=query or None, headers=hdrs or None)

    def query_plant_price_unit_list(self, *, app_id: Any = None, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/elecpriceservice/v1/currency

        App: ``RequestApi.queryPlantPriceUnitList`` → ``Observable<List<StationPriceUnit>>``
        """
        target = "/rest/dp/elecpriceservice/v1/currency"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("GET", target, params=query or None, headers=hdrs or None)

    def query_plant_store_kp_i(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/business/v1/stationinfo/station-statistical-information

        App: ``RequestApi.queryPlantStoreKpI`` → ``Observable<BaseBeanBo<List<PlantKpiBo>>>``
        """
        target = "/rest/pvms/web/business/v1/stationinfo/station-statistical-information"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_poverty_list(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/poverty/v1/povertyall/listpoorweb

        App: ``RequestApi.queryPovertyList`` → ``Observable<BaseBeanBo<PageBaseEntity<PovertyItemBo>>>``
        """
        target = "/rest/pvms/web/poverty/v1/povertyall/listpoorweb"
        return self._c.request("POST", target, params=None, json=body)

    def query_power_use_device_list(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/device/v1/load/cards

        App: ``RequestApi.queryPowerUseDeviceList`` → ``Observable<BaseEntityBo<List<PowerUseBo>>>``
        """
        target = "/rest/dp/pvms/device/v1/load/cards"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_price_expires_remind(self, dn: str, *, app_id: Any = None) -> Any:
        """GET rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/notification

        App: ``RequestApi.queryPriceExpiresRemind`` → ``Observable<String>``
        """
        target = "rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/notification"
        target = target.replace("{dn}", quote(str(dn), safe=""))
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("GET", target, params=None, headers=hdrs or None)

    def query_private_status(self) -> Any:
        """GET /rest/pvms/web/privacy/v1/privacy/has-agreed

        App: ``RequestApi.queryPrivateStatus`` → ``Observable<BaseBeanBo<Boolean>>``
        """
        target = "/rest/pvms/web/privacy/v1/privacy/has-agreed"
        return self._c.request("GET", target, params=None)

    def query_project_list(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/config/domain/v1/smart-design/project-list

        App: ``RequestApi.queryProjectList`` → ``Observable<ProjectVoListBean>``
        """
        target = "/rest/neteco/web/config/domain/v1/smart-design/project-list"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_project_progress(self, *, station_dn_id: Any = None, plan_id: Any = None) -> Any:
        """GET /rest/dp/pvms/station/v1/layout/sync-progress

        App: ``RequestApi.queryProjectProgress`` → ``Observable<LayoutSyncProgress>``
        """
        target = "/rest/dp/pvms/station/v1/layout/sync-progress"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDnId", station_dn_id)
        _add(query, "planId", plan_id)
        return self._c.request("GET", target, params=query or None)

    def query_region_list(self) -> Any:
        """GET /rest/pvms/web/demouser/v1/region-list

        App: ``RequestApi.queryRegionList`` → ``Observable<BaseEntityBo<RegionListBo>>``
        """
        target = "/rest/pvms/web/demouser/v1/region-list"
        return self._c.request("GET", target, params=None)

    def query_register_info_used(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/organization/v1/user/check/unique

        App: ``RequestApi.queryRegisterInfoUsed`` → ``Observable<RegisterInfoUsedBo>``
        """
        target = "/rest/dp/pvms/organization/v1/user/check/unique"
        return self._c.request("POST", target, params=None, json=body)

    def query_register_valid_code_image(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/security/v1/pictureVerifyCode

        App: ``RequestApi.queryRegisterValidCodeImage`` → ``Observable<ImageCodeBo>``
        """
        target = "/rest/pvms/web/security/v1/pictureVerifyCode"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_sdr_switch(self, *, dn_id: Any = None) -> Any:
        """GET /rest/dp/pvms/energy/storage/v1/smart-disaster-recovery/switch

        App: ``RequestApi.querySDRSwitch`` → ``Observable<BaseEntityBo<SDRCanSupportOpen>>``
        """
        target = "/rest/dp/pvms/energy/storage/v1/smart-disaster-recovery/switch"
        query: list[tuple[str, Any]] = []
        _add(query, "dnId", dn_id)
        return self._c.request("GET", target, params=query or None)

    def query_secure_policy(self) -> Any:
        """GET /rest/pvms/web/security/v1/policy

        App: ``RequestApi.querySecurePolicy`` → ``Observable<SecurePolicyBo>``
        """
        target = "/rest/pvms/web/security/v1/policy"
        return self._c.request("GET", target, params=None)

    def query_server_point(self) -> Any:
        """POST /rest/pvms/web/server/v1/servermgmt/list-unforbidden-server

        App: ``RequestApi.queryServerPoint`` → ``Observable<BaseBeanBo<List<ServerPointBo>>>``
        """
        target = "/rest/pvms/web/server/v1/servermgmt/list-unforbidden-server"
        return self._c.request("POST", target, params=None)

    def query_server_time_zone_list(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/pvms/v1/timezone-management/timezone-info-list

        App: ``RequestApi.queryServerTimeZoneList`` → ``Observable<BaseBeanBo<TimeZoneBo>>``
        """
        target = "/rest/neteco/pvms/v1/timezone-management/timezone-info-list"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_share_station_info(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/sharestation/v1/config-signal

        App: ``RequestApi.queryShareStationInfo`` → ``Observable<BaseBeanBo<List<ConfigSignalBo>>>``
        """
        target = "/rest/pvms/web/sharestation/v1/config-signal"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_share_user_device_list(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/charge/v1/share-devices

        App: ``RequestApi.queryShareUserDeviceList`` → ``Observable<OnlyDataBaseBean<List<ShareUserDeviceBean>>>``
        """
        target = "/rest/dp/pvms/charge/v1/share-devices"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_share_user_station_list(self) -> Any:
        """GET /rest/dp/pvms/charge/v1/share-stations

        App: ``RequestApi.queryShareUserStationList`` → ``Observable<OnlyDataBaseBean<List<ShareUserStationBean>>>``
        """
        target = "/rest/dp/pvms/charge/v1/share-stations"
        return self._c.request("GET", target, params=None)

    def query_single_station_device_type_list(self, *, out_moc_ids: Any = None, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/config/device/v1/app/device-moc-type

        App: ``RequestApi.querySingleStationDeviceTypeList`` → ``Observable<BaseBeanBo<List<SingleStationDeviceTypeBo>>>``
        """
        target = "/rest/neteco/web/config/device/v1/app/device-moc-type"
        query: list[tuple[str, Any]] = []
        _add(query, "outMocIds", out_moc_ids)
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_smart_load_status(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/dpaiplugin/v1/aifc/smart-load/app/status

        App: ``RequestApi.querySmartLoadStatus`` → ``Observable<BaseBeanBo<SmartChargeInfoOuterBean>>``
        """
        target = "/rest/dp/pvms/dpaiplugin/v1/aifc/smart-load/app/status"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station(self, *, dn: Any = None) -> Any:
        """GET /rest/pvms/web/status/v1/stations

        App: ``RequestApi.queryStation`` → ``Observable<BaseBeanBo<PatrolStation>>``
        """
        target = "/rest/pvms/web/status/v1/stations"
        query: list[tuple[str, Any]] = []
        _add(query, "dn", dn)
        return self._c.request("GET", target, params=query or None)

    def query_station_ai_config(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/app/dpaiplugin/aifc/queryGodRevenue/v1

        App: ``RequestApi.queryStationAIConfig`` → ``Observable<BaseBeanBo<AIEnergyConfigBo>>``

        Body ``AIEnergyConfigReq``: ``isUpgradeCronQuery``, ``isUserOpen``, ``plantDn``
        """
        target = "/rest/neteco/app/dpaiplugin/aifc/queryGodRevenue/v1"
        return self._c.request("POST", target, params=None, json=body)

    def query_station_all_config(self, *, station_dn_id: Any = None) -> Any:
        """GET /rest/pvms/station/v1/overview/station-config-all

        App: ``RequestApi.queryStationAllConfig`` → ``Observable<StationConfigBean>``
        """
        target = "/rest/pvms/station/v1/overview/station-config-all"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDnId", station_dn_id)
        return self._c.request("GET", target, params=query or None)

    def query_station_config(self, *, station_dn_id: Any = None, config_key: Any = None) -> Any:
        """GET /rest/pvms/web/station/v1/overview/station-config

        App: ``RequestApi.queryStationConfig`` → ``Observable<StationConfigBean>``
        """
        target = "/rest/pvms/web/station/v1/overview/station-config"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDnId", station_dn_id)
        _add(query, "configKey", config_key)
        return self._c.request("GET", target, params=query or None)

    def query_station_detail(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/overview/station-detail

        App: ``RequestApi.queryStationDetail`` → ``Observable<BaseBeanBo<StationDetailInfoBo>>``
        """
        target = "/rest/pvms/web/station/v1/overview/station-detail"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_detail_real_kpi_chart(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/report/v1/station/home-station-kpi-chart

        App: ``RequestApi.queryStationDetailRealKpiChart`` → ``Observable<BaseBeanBo<StationKpiCharDataBo>>``

        Body ``StationKpiChartArgBean``: ``moList``, ``showNegativeRevenue``, ``statDim``, ``statTime``, ``statType``, ``timeZone``, ``timeZoneStr``, ``code``, ``name``
        """
        target = "/rest/pvms/web/report/v1/station/home-station-kpi-chart"
        return self._c.request("POST", target, params=None, json=body)

    def query_station_device_upgrade(self, *, type: Any = None, parent_task_id: Any = None, task_ids: Any = None, page_no: Any = None, page_size: Any = None, zone_id: Any = None) -> Any:
        """GET /rest/dp/iotdm/lifecycle/v1/app/upgrade-tasks

        App: ``RequestApi.queryStationDeviceUpgrade`` → ``Observable<BaseDataBo<List<StationDeviceUpdateBo>>>``
        """
        target = "/rest/dp/iotdm/lifecycle/v1/app/upgrade-tasks"
        query: list[tuple[str, Any]] = []
        _add(query, "type", type)
        _add(query, "parentTaskId", parent_task_id)
        _add(query, "taskIds", task_ids)
        _add(query, "pageNo", page_no)
        _add(query, "pageSize", page_size)
        hdrs: dict[str, str] = {}
        if zone_id is not None:
            hdrs["zone-id"] = str(zone_id)
        return self._c.request("GET", target, params=query or None, headers=hdrs or None)

    def query_station_diagram(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/diagram

        App: ``RequestApi.queryStationDiagram`` → ``Observable<BaseBeanBo<List<ImageUpInfoBo>>>``
        """
        target = "/rest/pvms/web/station/v1/diagram"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_diagram_new(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/diagram

        App: ``RequestApi.queryStationDiagramNew`` → ``Observable<BaseBeanBo<List<ImageRemoteInfo>>>``
        """
        target = "/rest/pvms/web/station/v1/diagram"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_energy_balance(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/overview/energy-balance

        App: ``RequestApi.queryStationEnergyBalance`` → ``Observable<BaseBeanBo<StationEnergyManageBean>>``
        """
        target = "/rest/pvms/web/station/v1/overview/energy-balance"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_energy_balance_v2(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v2/overview/energy-balance

        App: ``RequestApi.queryStationEnergyBalanceV2`` → ``Observable<BaseBeanBo<StationEnergyManageBean>>``
        """
        target = "/rest/pvms/web/station/v2/overview/energy-balance"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_energy_flow(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/overview/energy-flow

        App: ``RequestApi.queryStationEnergyFlow`` → ``Observable<BaseBeanBo<StationEnergyFlowBo>>``
        """
        target = "/rest/pvms/web/station/v1/overview/energy-flow"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_energy_flow_live_data(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/overview/energyflow-live

        App: ``RequestApi.queryStationEnergyFlowLiveData`` → ``Observable<BaseBeanBo<StationEnergyFlowBo>>``
        """
        target = "/rest/pvms/web/station/v1/overview/energyflow-live"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_energy_flow_refresh(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/overview/energyflow-reflashconf

        App: ``RequestApi.queryStationEnergyFlowRefresh`` → ``Observable<BaseBeanBo<EnergyFlowRefreshBo>>``
        """
        target = "/rest/pvms/web/station/v1/overview/energyflow-reflashconf"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_energy_flow_v2(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v2/overview/energy-flow

        App: ``RequestApi.queryStationEnergyFlowV2`` → ``Observable<BaseBeanBo<StationEnergyFlowBo>>``
        """
        target = "/rest/pvms/web/station/v2/overview/energy-flow"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_energy_flow_v3(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v3/overview/energy-flow

        App: ``RequestApi.queryStationEnergyFlowV3`` → ``Observable<BaseBeanBo<StationEnergyFlowBo>>``
        """
        target = "/rest/pvms/web/station/v3/overview/energy-flow"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_kpi_data(self, *, station_dn: Any = None) -> Any:
        """GET /rest/pvms/web/station/v1/overview/station-kpi-data

        App: ``RequestApi.queryStationKpiData`` → ``Observable<StationKpiDataBean>``
        """
        target = "/rest/pvms/web/station/v1/overview/station-kpi-data"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDn", station_dn)
        return self._c.request("GET", target, params=query or None)

    def query_station_kpi_pk(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/stationkpi/v1/dns

        App: ``RequestApi.queryStationKpiPk`` → ``Observable<StationKpiPkBo>``
        """
        target = "/rest/pvms/web/stationkpi/v1/dns"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_layout(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/layout

        App: ``RequestApi.queryStationLayout`` → ``Observable<BaseBeanBo<StationLayoutBo>>``
        """
        target = "/rest/pvms/web/station/v1/layout"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_list(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/station/v1/station/station-list

        App: ``RequestApi.queryStationList`` → ``Observable<BaseBeanBo<PageBaseEntity<StationListItemBo>>>``

        Body ``StationListArg``: ``area``, ``curPage``, ``deviceType``, ``dns``, ``gridConnectedTime``, ``installedCapacity``, ``locale``, ``pageSize``, ``plantStatus``, ``plantType``, ``queryTime``, ``searchName``, ``sortDir``, ``sortId``, ``supportMDevice``, ``timeZone``
        """
        target = "/rest/pvms/web/station/v1/station/station-list"
        return self._c.request("POST", target, params=None, json=body)

    def query_station_manage_list(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/config/domain/v1/power-station/station-list

        App: ``RequestApi.queryStationManageList`` → ``Observable<BaseBeanBo<List<StationManageListItemBo>>>``
        """
        target = "/rest/neteco/web/config/domain/v1/power-station/station-list"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_map_list(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/station/map-station-list

        App: ``RequestApi.queryStationMapList`` → ``Observable<BaseBeanBo<List<StationMapBo>>>``
        """
        target = "/rest/pvms/web/station/v1/station/map-station-list"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_plant_price_unit(self, dn: str, *, app_id: Any = None, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/currency

        App: ``RequestApi.queryStationPlantPriceUnit`` → ``Observable<StationPriceUnit>``
        """
        target = "rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/currency"
        target = target.replace("{dn}", quote(str(dn), safe=""))
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("GET", target, params=query or None, headers=hdrs or None)

    def query_station_rate_status(self, *, plant_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/dpaiplugin/v1/aifc/dym-rate-opt/app/status

        App: ``RequestApi.queryStationRateStatus`` → ``Observable<BaseEntityBo<DynamicRateStatusBo>>``
        """
        target = "/rest/dp/pvms/dpaiplugin/v1/aifc/dym-rate-opt/app/status"
        query: list[tuple[str, Any]] = []
        _add(query, "plantDn", plant_dn)
        return self._c.request("GET", target, params=query or None)

    def query_station_rated_power_limit(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/config/domain/v3/power-station/check-threshold

        App: ``RequestApi.queryStationRatedPowerLimit`` → ``Observable<StationRatedPowerLimitBean>``
        """
        target = "/rest/neteco/web/config/domain/v3/power-station/check-threshold"
        return self._c.request("POST", target, params=None, json=body)

    def query_station_roof(self, *, station_dn: Any = None, caller_type: Any = None) -> Any:
        """GET /rest/dp/pvms/station/v1/layout/buildings

        App: ``RequestApi.queryStationRoof`` → ``Observable<RoofInfoResult>``
        """
        target = "/rest/dp/pvms/station/v1/layout/buildings"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDn", station_dn)
        _add(query, "callerType", caller_type)
        return self._c.request("GET", target, params=query or None)

    def query_station_running_status(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/station/v1/overview/running-status

        App: ``RequestApi.queryStationRunningStatus`` → ``Observable<BaseBeanBo<StationRunningStatusBean>>``
        """
        target = "/rest/dp/pvms/station/v1/overview/running-status"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_status_list(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/status/v1/advanced/app

        App: ``RequestApi.queryStationStatusList`` → ``Observable<StationStatusBo>``
        """
        target = "/rest/pvms/web/status/v1/advanced/app"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_weathers(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/weather/v1/station-weathers

        App: ``RequestApi.queryStationWeathers`` → ``Observable<BaseBeanBo<List<StationWeatherBo>>>``
        """
        target = "/rest/pvms/web/weather/v1/station-weathers"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_support_auto_upgrade(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/imodbus/v1/upgrade-management/support-auto-upgrade

        App: ``RequestApi.querySupportAutoUpgrade`` → ``Observable<AutoUpgradeBo>``
        """
        target = "/rest/neteco/web/imodbus/v1/upgrade-management/support-auto-upgrade"
        return self._c.request("POST", target, params=None, json=body)

    def query_task_station_list(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/inspect/v1/mo

        App: ``RequestApi.queryTaskStationList`` → ``Observable<BaseBeanBo<MoStationBo>>``
        """
        target = "/rest/pvms/web/inspect/v1/mo"
        return self._c.request("POST", target, params=None, json=body)

    def query_unbind_area(self) -> Any:
        """GET /rest/dp/pvms/station/v1/station-unbound-area

        App: ``RequestApi.queryUnbindArea`` → ``Observable<BaseDataBo<List<StationZoneItemBo>>>``
        """
        target = "/rest/dp/pvms/station/v1/station-unbound-area"
        return self._c.request("GET", target, params=None)

    def query_user_by_plant(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/phoneapp/v2/fusionsolarbusiness/users/queryUserBySiteDn

        App: ``RequestApi.queryUserByPlant`` → ``Observable<BaseBeanBo<List<ContactInfoBo>>>``
        """
        target = "/rest/neteco/phoneapp/v2/fusionsolarbusiness/users/queryUserBySiteDn"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_user_company_role_list(self, *, version: Any = None, company_dn: Any = None) -> Any:
        """GET /rest/neteco/web/organization/v2/role/company

        App: ``RequestApi.queryUserCompanyRoleList`` → ``Observable<BaseEntityBo<List<RoleInfoBo>>>``
        """
        target = "/rest/neteco/web/organization/v2/role/company"
        query: list[tuple[str, Any]] = []
        _add(query, "version", version)
        _add(query, "company-dn", company_dn)
        return self._c.request("GET", target, params=query or None)

    def query_user_current_company(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/organization/v2/company/current

        App: ``RequestApi.queryUserCurrentCompany`` → ``Observable<BaseBeanBo<CompanyInfoBo>>``
        """
        target = "/rest/neteco/web/organization/v2/company/current"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_user_detail_info(self, user_id: str) -> Any:
        """GET /rest/neteco/web/organization/v2/users/{userId}

        App: ``RequestApi.queryUserDetailInfo`` → ``Observable<BaseEntityBo<UserDetailInfoBo<RoleInfoBo>>>``
        """
        target = "/rest/neteco/web/organization/v2/users/{userId}"
        target = target.replace("{userId}", quote(str(user_id), safe=""))
        return self._c.request("GET", target, params=None)

    def query_user_manager_list(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/organization/v2/users

        App: ``RequestApi.queryUserManagerList`` → ``Observable<BaseEntityBo<BaseUserManagePageBo<UserDetailInfoBo<RoleInfoBo>>>>``
        """
        target = "/rest/neteco/web/organization/v2/users"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_user_manager_list_v2(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/dporganizationwebsite/v2/users/query

        App: ``RequestApi.queryUserManagerListV2`` → ``Observable<BaseEntityBo<BaseUserManagePageBo<UserDetailInfoBo<RoleInfoBo>>>>``
        """
        target = "/rest/dp/pvms/dporganizationwebsite/v2/users/query"
        return self._c.request("POST", target, params=None, json=body)

    def query_user_operation_set(self) -> Any:
        """GET /rest/neteco/phoneapp/v1/authenticate/v1/queryOperationSet

        App: ``RequestApi.queryUserOperationSet`` → ``Observable<UserRolesBo>``
        """
        target = "/rest/neteco/phoneapp/v1/authenticate/v1/queryOperationSet"
        return self._c.request("GET", target, params=None)

    def query_user_operator_permission(self) -> Any:
        """POST /rest/neteco/phoneapp/v1/datacenter/roleopers

        App: ``RequestApi.queryUserOperatorPermission`` → ``Observable<UserRolesBo>``
        """
        target = "/rest/neteco/phoneapp/v1/datacenter/roleopers"
        return self._c.request("POST", target, params=None)

    def query_verify_code(self, *, app_id: Any = None, instance_id: Any = None, zone_id: Any = None, body: Any = None) -> Any:
        """POST /rest/dp/uidm/auth/v3/send-verify-code

        App: ``RequestApi.queryVerifyCode`` → ``Observable<BaseBeanBo<Boolean>>``

        Body ``GetContactVerifyCodeBo``: ``areaCode``, ``clientMode``, ``identity``, ``nationCode``, ``scene``, ``type``, ``uid``, ``userId``
        """
        target = "/rest/dp/uidm/auth/v3/send-verify-code"
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        if instance_id is not None:
            hdrs["instance-Id"] = str(instance_id)
        if zone_id is not None:
            hdrs["zone-id"] = str(zone_id)
        return self._c.request("POST", target, params=None, json=body, headers=hdrs or None)

    def query_verify_code_2(self, *, roa_rand: Any = None, body: Any = None) -> Any:
        """POST /rest/neteco/appauthen/v1/smapp/app/verifycode

        App: ``RequestApi.queryVerifyCode`` → ``Observable<BaseEntityBo<String>>``
        """
        target = "/rest/neteco/appauthen/v1/smapp/app/verifycode"
        hdrs: dict[str, str] = {}
        if roa_rand is not None:
            hdrs["roaRand"] = str(roa_rand)
        return self._c.request("POST", target, params=None, json=body, headers=hdrs or None)

    def query_workflow_defect_user_ids(self, defect_or_inspect: str, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/{defectOrInspect}/v1/getTaskUser

        App: ``RequestApi.queryWorkflowDefectUserIds`` → ``Observable<BaseBeanBo<BaseBeanBo<BaseBeanBo<List<TaskUserBo>>>>>``

        Body ``PersonListParams``: ``dnList``, ``page``, ``pageSize``, ``stationDn``, ``userName``, ``dn``, ``procKey``, ``taskKey``, ``isCurrent``, ``isPass``
        """
        target = "/rest/pvms/web/{defectOrInspect}/v1/getTaskUser"
        target = target.replace("{defectOrInspect}", quote(str(defect_or_inspect), safe=""))
        return self._c.request("POST", target, params=None, json=body)

    def query_workflow_list_tasks(self, *, proc_id: Any = None) -> Any:
        """GET /rest/pvms/web/inspect/v1/listTasks

        App: ``RequestApi.queryWorkflowListTasks`` → ``Observable<BaseBeanBo<PatrolTaskFlowData>>``
        """
        target = "/rest/pvms/web/inspect/v1/listTasks"
        query: list[tuple[str, Any]] = []
        _add(query, "procId", proc_id)
        return self._c.request("GET", target, params=query or None)

    def query_zone_list(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/station/area-list

        App: ``RequestApi.queryZoneList`` → ``Observable<BaseBeanBo<List<ZoneItemBo>>>``
        """
        target = "/rest/pvms/web/station/v1/station/area-list"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_zone_list_v3(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/dporganizationwebsite/v3/company/area-list

        App: ``RequestApi.queryZoneListV3`` → ``Observable<List<ZoneItemBo>>``
        """
        target = "/rest/dp/pvms/dporganizationwebsite/v3/company/area-list"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def re_invite_station_user(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/netecoorganizationservice/v2/users/invite-enterprise-user

        App: ``RequestApi.reInviteStationUser`` → ``Observable<Map<String, Object>>``
        """
        target = "/rest/dp/pvms/netecoorganizationservice/v2/users/invite-enterprise-user"
        return self._c.request("POST", target, params=None, json=body)

    def read_notification(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/systemnote/v1/systemnoteall/note

        App: ``RequestApi.readNotification`` → ``Observable<BaseBeanBo<List<UserMessageBo>>>``
        """
        target = "/rest/pvms/web/systemnote/v1/systemnoteall/note"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def recover_station_connect(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """POST /rest/dp/pvms/station/v1/connection

        App: ``RequestApi.recoverStationConnect`` → ``Observable<Void>``
        """
        target = "/rest/dp/pvms/station/v1/connection"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("POST", target, params=query or None)

    def remote_on_off(self) -> Any:
        """GET /rest/pvms/web/management/v1/config/remote_on_off

        App: ``RequestApi.remoteOnOff`` → ``Observable<BaseBeanBo<RemoteOnOffData>>``
        """
        target = "/rest/pvms/web/management/v1/config/remote_on_off"
        return self._c.request("GET", target, params=None)

    def report_app_user_log_out(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/appuser/v1/logout

        App: ``RequestApi.reportAppUserLogOut`` → ``Observable<BaseBeanBo<ReportUserBo>>``

        Body ``AppOnlineInfo``: ``companyDN``, ``latitude``, ``loginTime``, ``longitude``, ``status``, ``userID``, ``userName``
        """
        target = "/rest/pvms/web/appuser/v1/logout"
        return self._c.request("POST", target, params=None, json=body)

    def request_defect_detail(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/defect/v1/list

        App: ``RequestApi.requestDefectDetail`` → ``Observable<BaseBeanBo<DefectDetail>>``

        Body ``DefectStatusParams``: ``ownerId``, ``pageNo``, ``pageSize``, ``procState``, ``_timestamp``, ``dealResult``, ``startTime``, ``endTime``
        """
        target = "/rest/pvms/web/defect/v1/list"
        return self._c.request("POST", target, params=None, json=body)

    def request_list_item_report(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/inspect/v1/listhistory

        App: ``RequestApi.requestListItemReport`` → ``Observable<BaseBeanBo<List<TaskDetailBeanBo>>>``
        """
        target = "/rest/pvms/web/inspect/v1/listhistory"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def request_zone_info(self) -> Any:
        """GET rest/dpcloud/tenant/web/v1/zone-list

        App: ``RequestApi.requestZoneInfo`` → ``Observable<List<ZoneInfoBean>>``
        """
        target = "rest/dpcloud/tenant/web/v1/zone-list"
        return self._c.request("GET", target, params=None)

    def reset_credential(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """PUT /rest/dp/pvms/web/nbi/v2/application-credential

        App: ``RequestApi.resetCredential`` → ``Observable<BaseBeanBo<CredentialBean>>``
        """
        target = "/rest/dp/pvms/web/nbi/v2/application-credential"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("PUT", target, params=query or None)

    def reset_pwd(self, *, body: Any = None) -> Any:
        """PUT /rest/pvms/web/security/v1/value

        App: ``RequestApi.resetPwd`` → ``Observable<BaseBeanBo<ResetPwdBo>>``
        """
        target = "/rest/pvms/web/security/v1/value"
        return self._c.request("PUT", target, params=None, json=body)

    def reset_user_pwd(self, user_id: str, *, body: Any = None) -> Any:
        """PUT /rest/neteco/web/organization/v2/users/{user-id}/value

        App: ``RequestApi.resetUserPwd`` → ``Observable<BaseBeanBo<UserManageResetPwdBo>>``

        Body ``PasswordConfig``: ``isInitialPassword``, ``newPassword``
        """
        target = "/rest/neteco/web/organization/v2/users/{user-id}/value"
        target = target.replace("{user-id}", quote(str(user_id), safe=""))
        return self._c.request("PUT", target, params=None, json=body)

    def revoke_auth(self, *, client_id: Any = None) -> Any:
        """DELETE /rest/dp/pvms/web/nbi/v1/north-app/auth/oauth2/auth-info

        App: ``RequestApi.revokeAuth`` → ``Observable<AuthBean<AuthSingleBo>>``
        """
        target = "/rest/dp/pvms/web/nbi/v1/north-app/auth/oauth2/auth-info"
        query: list[tuple[str, Any]] = []
        _add(query, "clientId", client_id)
        return self._c.request("DELETE", target, params=query or None)

    def save_opinion(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/feedback/v1/feedback/save-opinion

        App: ``RequestApi.saveOpinion`` → ``Observable<BaseBeanBo<Object>>``

        Body ``OpinionMsgParams``: ``appLog``, ``appLogName``, ``imagePath``, ``opinionContent``, ``opinionType``, ``starRating``, ``filterScoring``, ``type``
        """
        target = "/rest/pvms/web/feedback/v1/feedback/save-opinion"
        return self._c.request("POST", target, params=None, json=body)

    def save_station_kpi_config(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/station/v1/overview/station-config

        App: ``RequestApi.saveStationKpiConfig`` → ``Observable<StationSetConfigResult>``
        """
        target = "/rest/pvms/web/station/v1/overview/station-config"
        return self._c.request("POST", target, params=None, json=body)

    def save_station_layout(self, *, files: Any = None) -> Any:
        """POST /rest/pvms/web/station/v1/layout

        App: ``RequestApi.saveStationLayout`` → ``Observable<BaseBeanBo<Boolean>>``
        """
        target = "/rest/pvms/web/station/v1/layout"
        return self._c.request("POST", target, params=None, files=files)

    def send_and_check_verify_code(self, *, body: Any = None) -> Any:
        """POST /rest/plat/smapp/v1/users/verification-code

        App: ``RequestApi.sendAndCheckVerifyCode`` → ``Observable<GetMessageCode>``

        Body ``GetUserPhoneVerifyCode``: ``code``, ``content``, ``duration``, ``identity``, ``method``, ``nationCode``, ``organizationId``, ``scene``, ``subject``, ``type``, ``userId``
        """
        target = "/rest/plat/smapp/v1/users/verification-code"
        return self._c.request("POST", target, params=None, json=body)

    def send_apply_verify_code(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/dporganizationwebsite/v2/users/verify-code

        App: ``RequestApi.sendApplyVerifyCode`` → ``Observable<db7<Void>>``
        """
        target = "/rest/dp/pvms/dporganizationwebsite/v2/users/verify-code"
        return self._c.request("POST", target, params=None, json=body)

    def send_email_phone_code(self, *, company_name: Any = None, body: Any = None) -> Any:
        """POST /rest/pvms/web/company/v1/sendemail

        App: ``RequestApi.sendEmailPhoneCode`` → ``Observable<VerifyContactBo>``
        """
        target = "/rest/pvms/web/company/v1/sendemail"
        query: list[tuple[str, Any]] = []
        _add(query, "companyName", company_name)
        return self._c.request("POST", target, params=query or None, json=body)

    def send_or_auth_email_verify_code(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/security/v1/verification_code

        App: ``RequestApi.sendOrAuthEmailVerifyCode`` → ``Observable<BaseBeanBo<SendValidEmailCodeBean>>``

        Body ``SendValidEmailParam``: ``areaCode``, ``identity``, ``uid``, ``type``, ``method``, ``code``
        """
        target = "/rest/pvms/web/security/v1/verification_code"
        return self._c.request("POST", target, params=None, json=body)

    def set_ai_assistant_user_toggle(self, *, body: Any = None) -> Any:
        """PUT /rest/dp/pvms/pvmsextwebservice/v1/ai-assistant/users/toggle

        App: ``RequestApi.setAiAssistantUserToggle`` → ``Observable<db7<Void>>``
        """
        target = "/rest/dp/pvms/pvmsextwebservice/v1/ai-assistant/users/toggle"
        return self._c.request("PUT", target, params=None, json=body)

    def set_ai_enable(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/app/dpaiplugin/aifc/switch/v1

        App: ``RequestApi.setAIEnable`` → ``Observable<AIResponseBo>``

        Body ``AIEnergyStatusSwitchReq``: ``isSignDisclaimer``, ``plantDn``, ``status``, ``userName``
        """
        target = "/rest/neteco/app/dpaiplugin/aifc/switch/v1"
        return self._c.request("POST", target, params=None, json=body)

    def set_ai_enable_v2(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/dpaiplugin/v2/aifc/app/switch

        App: ``RequestApi.setAIEnableV2`` → ``Observable<AIResponseBo>``

        Body ``AIEnergyV2SwitchReq``: ``authUpgrade``, ``plantDn``, ``signAndOpen``, ``status``
        """
        target = "/rest/dp/pvms/dpaiplugin/v2/aifc/app/switch"
        return self._c.request("POST", target, params=None, json=body)

    def set_ai_enable_v2_with_message(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/dpaiplugin/v2/aifc/app/switch

        App: ``RequestApi.setAIEnableV2WithMessage`` → ``Observable<Map<String, String>>``

        Body ``AIEnergyV2SwitchReq``: ``authUpgrade``, ``plantDn``, ``signAndOpen``, ``status``
        """
        target = "/rest/dp/pvms/dpaiplugin/v2/aifc/app/switch"
        return self._c.request("POST", target, params=None, json=body)

    def set_auth_info_detail_item_status(self, *, body: Any = None) -> Any:
        """PUT /rest/dp/pvms/web/nbi/v1/north-app/auth/oauth2/auth-info

        App: ``RequestApi.setAuthInfoDetailItemStatus`` → ``Observable<AuthBean<AuthSingleBo>>``

        Body ``AuthSingleSet``: ``clientId``, ``modifyScopeInfo``, ``scopeId``, ``status``
        """
        target = "/rest/dp/pvms/web/nbi/v1/north-app/auth/oauth2/auth-info"
        return self._c.request("PUT", target, params=None, json=body)

    def set_auto_receive_policy(self, *, category: Any = None, auto_receive: Any = None) -> Any:
        """POST /rest/dp/pvms/event/v1/event/auto-receive-policy

        App: ``RequestApi.setAutoReceivePolicy`` → ``Observable<db7<Void>>``
        """
        target = "/rest/dp/pvms/event/v1/event/auto-receive-policy"
        query: list[tuple[str, Any]] = []
        _add(query, "category", category)
        _add(query, "autoReceive", auto_receive)
        return self._c.request("POST", target, params=query or None)

    def set_charge_config_info(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/device/set-config-info

        App: ``RequestApi.setChargeConfigInfo`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/neteco/web/homemgr/v1/device/set-config-info"
        return self._c.request("POST", target, params=None, json=body)

    def set_config_signals(self, *, dn: Any = None, change_values: Any = None, form: dict[str, Any] | None = None) -> Any:
        """POST /rest/pvms/web/device/v1/deviceExt/set-config-signals

        App: ``RequestApi.setConfigSignals`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/pvms/web/device/v1/deviceExt/set-config-signals"
        data: dict[str, Any] = dict(form or {})
        if dn is not None:
            data["dn"] = dn
        if change_values is not None:
            data["changeValues"] = change_values
        return self._c.request("POST", target, params=None, data=data or None)

    def set_control_signal(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /rest/neteco/config/v1/monitor/config/set-control-signal

        App: ``RequestApi.setControlSignal`` → ``Observable<BaseEntityBo>``
        """
        target = "/rest/neteco/config/v1/monitor/config/set-control-signal"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def set_custom_operation_msg_read(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/dpoperation/message/v1/operation-msg/hasread

        App: ``RequestApi.setCustomOperationMsgRead`` → ``Observable<BaseEntityBo<Void>>``
        """
        target = "/rest/dp/pvms/dpoperation/message/v1/operation-msg/hasread"
        return self._c.request("POST", target, params=None, json=body)

    def set_event_has_read(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """POST /rest/dp/pvms/event/v1/event/hasread

        App: ``RequestApi.setEventHasRead`` → ``Observable<db7<Void>>``
        """
        target = "/rest/dp/pvms/event/v1/event/hasread"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("POST", target, params=query or None)

    def set_grid_tariffs(self, *, app_id: Any = None, body: Any = None) -> Any:
        """PUT /rest/dp/elecpriceservice/v1/ongrid-tariff

        App: ``RequestApi.setGridTariffs`` → ``Observable<Boolean>``
        """
        target = "/rest/dp/elecpriceservice/v1/ongrid-tariff"
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("PUT", target, params=None, json=body, headers=hdrs or None)

    def set_load_shedding_region(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/energy/storage/v1/loadshedding/query-areas

        App: ``RequestApi.setLoadSheddingRegion`` → ``Observable<BaseEntityBo<Boolean>>``
        """
        target = "/rest/dp/pvms/energy/storage/v1/loadshedding/query-areas"
        return self._c.request("POST", target, params=None, json=body)

    def set_load_shedding_switch_status(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/energy/storage/v1/loadshedding/switch

        App: ``RequestApi.setLoadSheddingSwitchStatus`` → ``Observable<SimpleOperateResponseBean>``
        """
        target = "/rest/dp/pvms/energy/storage/v1/loadshedding/switch"
        return self._c.request("POST", target, params=None, json=body)

    def set_multi_signals(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/device/v1/device-ext/multi-signals

        App: ``RequestApi.setMultiSignals`` → ``Observable<BaseBeanBo<List<ChangeDnResult>>>``
        """
        target = "/rest/dp/pvms/device/v1/device-ext/multi-signals"
        return self._c.request("POST", target, params=None, json=body)

    def set_negative_price(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/dpaiplugin/v1/aifc/negative-rate/app/switch

        App: ``RequestApi.setNegativePrice`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/dp/pvms/dpaiplugin/v1/aifc/negative-rate/app/switch"
        return self._c.request("POST", target, params=None, json=body)

    def set_orb_domain_remind_installer(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/device/v1/oem/station-modify-connect-addr

        App: ``RequestApi.setOrbDomainRemindInstaller`` → ``Observable<HashMap<String, Boolean>>``
        """
        target = "/rest/dp/pvms/device/v1/oem/station-modify-connect-addr"
        return self._c.request("POST", target, params=None, json=body)

    def set_orb_domain_remind_owner(self) -> Any:
        """POST /rest/dp/pvms/device/v1/oem/user-modify-connect-addr

        App: ``RequestApi.setOrbDomainRemindOwner`` → ``Observable<HashMap<String, Boolean>>``
        """
        target = "/rest/dp/pvms/device/v1/oem/user-modify-connect-addr"
        return self._c.request("POST", target, params=None)

    def set_price_expires_remind(self, dn: str, *, app_id: Any = None, body: Any = None) -> Any:
        """PUT rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/notification

        App: ``RequestApi.setPriceExpiresRemind`` → ``Observable<Boolean>``
        """
        target = "rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/notification"
        target = target.replace("{dn}", quote(str(dn), safe=""))
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("PUT", target, params=None, json=body, headers=hdrs or None)

    def set_sdr_config(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/energy/storage/v1/smart-disaster-recovery/switch

        App: ``RequestApi.setSDRConfig`` → ``Observable<BaseBeanBo<Void>>``

        Body ``SDRConfigData``: ``dnId``, ``normalWarningSoc``, ``pushAreaCode``, ``pushAreaCodeName``, ``sdrSwitch``, ``specialWarningSoc``
        """
        target = "/rest/dp/pvms/energy/storage/v1/smart-disaster-recovery/switch"
        return self._c.request("POST", target, params=None, json=body)

    def set_shedding_basic_soc(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/energy/storage/v1/loadshedding/full-soc/config

        App: ``RequestApi.setSheddingBasicSoc`` → ``Observable<BaseEntityBo<Boolean>>``
        """
        target = "/rest/dp/pvms/energy/storage/v1/loadshedding/full-soc/config"
        return self._c.request("POST", target, params=None, json=body)

    def set_shedding_period_soc(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/energy/storage/v1/loadshedding/sharing-soc/config

        App: ``RequestApi.setSheddingPeriodSoc`` → ``Observable<BaseEntityBo<Boolean>>``
        """
        target = "/rest/dp/pvms/energy/storage/v1/loadshedding/sharing-soc/config"
        return self._c.request("POST", target, params=None, json=body)

    def set_signal_info(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /rest/neteco/config/device/v1/config/set-signal

        App: ``RequestApi.setSignalInfo`` → ``Observable<BaseEntityBo>``
        """
        target = "/rest/neteco/config/device/v1/config/set-signal"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def set_signal_info_power_station(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /rest/neteco/web/config/domain/v1/power-station/set-signal

        App: ``RequestApi.setSignalInfoPowerStation`` → ``Observable<BaseEntityBo>``
        """
        target = "/rest/neteco/web/config/domain/v1/power-station/set-signal"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def set_signal_with_auth_code(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/device/v1/universal/set-signal-with-auth

        App: ``RequestApi.setSignalWithAuthCode`` → ``Observable<Map<String, Object>>``
        """
        target = "/rest/dp/pvms/device/v1/universal/set-signal-with-auth"
        return self._c.request("POST", target, params=None, json=body)

    def set_signal_with_random_val(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /rest/neteco/config/device/v1/config/set-signal-with-randomval

        App: ``RequestApi.setSignalWithRandomVal`` → ``Observable<BaseEntityBo>``
        """
        target = "/rest/neteco/config/device/v1/config/set-signal-with-randomval"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def set_station_plant_price_unit(self, dn: str, *, app_id: Any = None, body: Any = None) -> Any:
        """PUT rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/currency

        App: ``RequestApi.setStationPlantPriceUnit`` → ``Observable<Boolean>``
        """
        target = "rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/currency"
        target = target.replace("{dn}", quote(str(dn), safe=""))
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("PUT", target, params=None, json=body, headers=hdrs or None)

    def set_store_lock_config(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/dpaiplugin/v1/aifc/storage-lock/app/config-lock

        App: ``RequestApi.setStoreLockConfig`` → ``Observable<BaseEntityBo<Void>>``

        Body ``StoreLockConfigRequest``: ``config``, ``plantDn``, ``singleClose``
        """
        target = "/rest/dp/pvms/dpaiplugin/v1/aifc/storage-lock/app/config-lock"
        return self._c.request("POST", target, params=None, json=body)

    def set_two_step_verify(self, *, body: Any = None) -> Any:
        """PUT /rest/dp/pvms/netecoorganizationservice/v1/users/two-step-verify

        App: ``RequestApi.setTwoStepVerify`` → ``Observable<db7<Void>>``
        """
        target = "/rest/dp/pvms/netecoorganizationservice/v1/users/two-step-verify"
        return self._c.request("PUT", target, params=None, json=body)

    def sign_clauses(self, *, legal_clause_ids: Any = None, client_version: Any = None) -> Any:
        """POST /rest/dpcloud/privacy/v1/clauses/confirmations

        App: ``RequestApi.signClauses`` → ``Observable<db7<Void>>``
        """
        target = "/rest/dpcloud/privacy/v1/clauses/confirmations"
        query: list[tuple[str, Any]] = []
        _add(query, "legalClauseIds", legal_clause_ids)
        hdrs: dict[str, str] = {}
        if client_version is not None:
            hdrs["client-version"] = str(client_version)
        return self._c.request("POST", target, params=query or None, headers=hdrs or None)

    def sign_emma_status_industry(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/dpaiplugin/v2/aifc/app/self-activation/sign-statement

        App: ``RequestApi.signEmmaStatusIndustry`` → ``Observable<Void>``
        """
        target = "/rest/dp/pvms/dpaiplugin/v2/aifc/app/self-activation/sign-statement"
        return self._c.request("POST", target, params=None, json=body)

    def sort_power_use_device(self, *, body: Any = None) -> Any:
        """PUT /rest/dp/pvms/device/v1/load/cards

        App: ``RequestApi.sortPowerUseDevice`` → ``Observable<BaseEntityBo>``
        """
        target = "/rest/dp/pvms/device/v1/load/cards"
        return self._c.request("PUT", target, params=None, json=body)

    def start_charge(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/charger/charge/start-charge

        App: ``RequestApi.startCharge`` → ``Observable<db7<Void>>``

        Body ``StartChargeParamsRequest``: ``accountId``, ``dnId``, ``gunNumber``
        """
        target = "/rest/neteco/web/homemgr/v1/charger/charge/start-charge"
        return self._c.request("POST", target, params=None, json=body)

    def start_opt_search(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/device/v1/start-optimizer-search

        App: ``RequestApi.startOptSearch`` → ``Observable<BaseBeanBo>``
        """
        target = "/rest/pvms/web/device/v1/start-optimizer-search"
        return self._c.request("POST", target, params=None, json=body)

    def station_invite_user(self) -> Any:
        """GET /rest/dp/pvms/netecoorganizationservice/v1/users/invite/country

        App: ``RequestApi.stationInviteUser`` → ``Observable<StationInviteUser>``
        """
        target = "/rest/dp/pvms/netecoorganizationservice/v1/users/invite/country"
        return self._c.request("GET", target, params=None)

    def station_invite_user_info(self, *, station_dn: Any = None) -> Any:
        """GET /rest/dp/pvms/netecoorganizationservice/v2/users/owner/invite-info

        App: ``RequestApi.stationInviteUserInfo`` → ``Observable<StationOwnerInfo>``
        """
        target = "/rest/dp/pvms/netecoorganizationservice/v2/users/owner/invite-info"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDn", station_dn)
        return self._c.request("GET", target, params=query or None)

    def stop_charge(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/charger/charge/stop-charge

        App: ``RequestApi.stopCharge`` → ``Observable<db7<Void>>``

        Body ``StopChargeParamsRequest``: ``dnId``, ``gunNumber``, ``orderNumber``, ``serialNumber``
        """
        target = "/rest/neteco/web/homemgr/v1/charger/charge/stop-charge"
        return self._c.request("POST", target, params=None, json=body)

    def submit_activation(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/device/v1/activation/submit

        App: ``RequestApi.submitActivation`` → ``Observable<BaseBeanBo<String>>``
        """
        target = "/rest/pvms/web/device/v1/activation/submit"
        return self._c.request("POST", target, params=None, json=body)

    def submit_assign_task(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/inspect/v1/assigntask

        App: ``RequestApi.submitAssignTask`` → ``Observable<BaseBeanBo<BaseBeanBo<Object>>>``

        Body ``AssignTaskParam``: ``currentTaskId``, ``operation``, ``suggestion``, ``taskId``, ``userId``
        """
        target = "/rest/pvms/web/inspect/v1/assigntask"
        return self._c.request("POST", target, params=None, json=body)

    def sync_signal_info(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/device/v1/sync-device-signals

        App: ``RequestApi.syncSignalInfo`` → ``Observable<BaseEntityBo>``
        """
        target = "/rest/pvms/web/device/v1/sync-device-signals"
        return self._c.request("POST", target, params=None, json=body)

    def sys_about_info(self, *, new_category: Any = None, x_app_type: Any = None) -> Any:
        """GET /rest/pvms/web/sysparamset/v1/sysabout/sys-aboutinfo

        App: ``RequestApi.sysAboutInfo`` → ``Observable<BaseBeanBo<List<ContactBean>>>``
        """
        target = "/rest/pvms/web/sysparamset/v1/sysabout/sys-aboutinfo"
        query: list[tuple[str, Any]] = []
        _add(query, "newCategory", new_category)
        hdrs: dict[str, str] = {}
        if x_app_type is not None:
            hdrs["x-app-type"] = str(x_app_type)
        return self._c.request("GET", target, params=query or None, headers=hdrs or None)

    def tree_select_station_v1(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/organization/v1/select-station

        App: ``RequestApi.treeSelectStationV1`` → ``Observable<TreeV1Response>``

        Body ``TreeV1Request``: ``displayCond``, ``filterCond``, ``pageParam``, ``parentDn``, ``treeDepth``, ``excludeShareStation``, ``self``, ``status``, ``mocIdInclude``, ``name``, ``nameType``, ``stationTypeIds``, ``needPage``, ``pageId``, ``pageSize``
        """
        target = "/rest/dp/pvms/organization/v1/select-station"
        return self._c.request("POST", target, params=None, json=body)

    def tree_v1(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/organization/v1/tree

        App: ``RequestApi.treeV1`` → ``Observable<TreeV1Response>``

        Body ``TreeV1Request``: ``displayCond``, ``filterCond``, ``pageParam``, ``parentDn``, ``treeDepth``, ``excludeShareStation``, ``self``, ``status``, ``mocIdInclude``, ``name``, ``nameType``, ``stationTypeIds``, ``needPage``, ``pageId``, ``pageSize``
        """
        target = "/rest/dp/pvms/organization/v1/tree"
        return self._c.request("POST", target, params=None, json=body)

    def un_bind_device(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/imodbus/v1/sunshine/unbind-devices

        App: ``RequestApi.unBindDevice`` → ``Observable<BaseEntityBo<Boolean>>``

        Body ``UnbindDeviceParameter``: ``language``, ``queryCondition``
        """
        target = "/rest/neteco/web/imodbus/v1/sunshine/unbind-devices"
        return self._c.request("POST", target, params=None, json=body)

    def un_bind_third_party_account_url(self, *, body: Any = None) -> Any:
        """POST /rest/dp/uidm/oauth/v1/idp/unbound-third-account

        App: ``RequestApi.unBindThirdPartyAccountUrl`` → ``Observable<db7<Void>>``
        """
        target = "/rest/dp/uidm/oauth/v1/idp/unbound-third-account"
        return self._c.request("POST", target, params=None, json=body)

    def unbind_station_user(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/netecoorganizationservice/v2/users/owner/unbind

        App: ``RequestApi.unbindStationUser`` → ``Observable<ResultCodeBean>``
        """
        target = "/rest/dp/pvms/netecoorganizationservice/v2/users/owner/unbind"
        return self._c.request("POST", target, params=None, json=body)

    def up_load_file(self, url: str, *, files: Any = None) -> Any:
        """POST <url>

        App: ``RequestApi.upLoadFile`` → ``Observable<BaseBeanBo<String>>``
        """
        target = url
        return self._c.request("POST", target, params=None, files=files)

    def up_load_file_2(self, *, files: Any = None) -> Any:
        """POST /rest/pvms/web/feedback/v1/feedback/uploadFile

        App: ``RequestApi.upLoadFile`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/pvms/web/feedback/v1/feedback/uploadFile"
        return self._c.request("POST", target, params=None, files=files)

    def up_load_file_3(self, *, files: Any = None) -> Any:
        """POST /rest/pvms/web/station/v1/station/upload-logo

        App: ``RequestApi.upLoadFile`` → ``Observable<BaseBeanBo<String>>``
        """
        target = "/rest/pvms/web/station/v1/station/upload-logo"
        return self._c.request("POST", target, params=None, files=files)

    def up_load_file_progress(self, url: str, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None, files: Any = None) -> Any:
        """POST <url>

        App: ``RequestApi.upLoadFileProgress`` → ``m60<BaseBeanBo<ImageUploadResult>>``
        """
        target = url
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("POST", target, params=query or None, files=files)

    def update_addition_tariff(self, dn: str, *, app_id: Any = None, body: Any = None) -> Any:
        """PUT /rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/addition-tariff

        App: ``RequestApi.updateAdditionTariff`` → ``Observable<Boolean>``
        """
        target = "/rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/addition-tariff"
        target = target.replace("{dn}", quote(str(dn), safe=""))
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("PUT", target, params=None, json=body, headers=hdrs or None)

    def update_basic_tariff(self, dn: str, *, app_id: Any = None, body: Any = None) -> Any:
        """PUT /rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/basic-tariff

        App: ``RequestApi.updateBasicTariff`` → ``Observable<Boolean>``
        """
        target = "/rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/basic-tariff"
        target = target.replace("{dn}", quote(str(dn), safe=""))
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("PUT", target, params=None, json=body, headers=hdrs or None)

    def update_bill_date(self, dn: str, vid: str, *, app_id: Any = None, body: Any = None) -> Any:
        """PUT /rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/tariffs/{vid}/bill-date

        App: ``RequestApi.updateBillDate`` → ``Observable<Boolean>``
        """
        target = "/rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/tariffs/{vid}/bill-date"
        target = target.replace("{dn}", quote(str(dn), safe=""))
        target = target.replace("{vid}", quote(str(vid), safe=""))
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("PUT", target, params=None, json=body, headers=hdrs or None)

    def update_charge_task(self, *, body: Any = None) -> Any:
        """PUT /rest/neteco/web/homemgr/v1/upgrade/operate-tasks

        App: ``RequestApi.updateChargeTask`` → ``Observable<BaseBeanBo<List<String>>>``

        Body ``ChargeUpdateParams``: ``operateType``, ``unitTaskIds``
        """
        target = "/rest/neteco/web/homemgr/v1/upgrade/operate-tasks"
        return self._c.request("PUT", target, params=None, json=body)

    def update_collected_user_info(self, *, body: Any = None) -> Any:
        """POST /rest/dpcloud/privacy/v1/collection

        App: ``RequestApi.updateCollectedUserInfo`` → ``Observable<String>``
        """
        target = "/rest/dpcloud/privacy/v1/collection"
        return self._c.request("POST", target, params=None, json=body)

    def update_declare_read_status(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/privacy/v1/sign/update-agree-status

        App: ``RequestApi.updateDeclareReadStatus`` → ``Observable<BaseBeanBo<String>>``
        """
        target = "/rest/dp/pvms/privacy/v1/sign/update-agree-status"
        return self._c.request("POST", target, params=None, json=body)

    def update_defect(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/defect/v1/updatedefect

        App: ``RequestApi.updateDefect`` → ``Observable<BaseBeanBo<Object>>``

        Body ``UpdateDefectProcess``: ``defectInfo``, ``process``
        """
        target = "/rest/pvms/web/defect/v1/updatedefect"
        return self._c.request("POST", target, params=None, json=body)

    def update_device_remote_upgrade_permission_status(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/netecoorganizationservice/v1/users/installer-auth-upgrade

        App: ``RequestApi.updateDeviceRemoteUpgradePermissionStatus`` → ``Observable<BaseBeanBo<String>>``
        """
        target = "/rest/dp/pvms/netecoorganizationservice/v1/users/installer-auth-upgrade"
        return self._c.request("POST", target, params=None, json=body)

    def update_diagram_position(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/station/v1/diagram/update-diagram-position

        App: ``RequestApi.updateDiagramPosition`` → ``Observable<BaseBeanBo<Boolean>>``
        """
        target = "/rest/pvms/web/station/v1/diagram/update-diagram-position"
        return self._c.request("POST", target, params=None, json=body)

    def update_disclaimer_status_post(self, *, is_select: Any = None, disclaimer: Any = None) -> Any:
        """POST /rest/pvms/web/privacy/v1/privacy/update-agree-status

        App: ``RequestApi.updateDisclaimerStatusPost`` → ``Observable<BaseBeanBo<String>>``
        """
        target = "/rest/pvms/web/privacy/v1/privacy/update-agree-status"
        query: list[tuple[str, Any]] = []
        _add(query, "isSelect", is_select)
        _add(query, "disclaimer", disclaimer)
        return self._c.request("POST", target, params=query or None)

    def update_energy_tariff(self, dn: str, *, app_id: Any = None, body: Any = None) -> Any:
        """PUT /rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/energy-tariff

        App: ``RequestApi.updateEnergyTariff`` → ``Observable<Boolean>``
        """
        target = "/rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/energy-tariff"
        target = target.replace("{dn}", quote(str(dn), safe=""))
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("PUT", target, params=None, json=body, headers=hdrs or None)

    def update_history_summary(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v1/fusionsolarbusiness/summary/create_report_summary_task

        App: ``RequestApi.updateHistorySummary`` → ``Observable<BaseBeanBo<Object>>``

        Body ``HistoricalRangeBo``: ``createTime``, ``currentPage``, ``dnIds``, ``endTime``, ``needPushEvent``, ``pageSize``, ``startTime``, ``summaryType``, ``userId``
        """
        target = "/rest/neteco/phoneapp/v1/fusionsolarbusiness/summary/create_report_summary_task"
        return self._c.request("POST", target, params=None, json=body)

    def update_layout_sheet_name(self, *, body: Any = None) -> Any:
        """PUT /rest/pvms/web/station/v1/layout/sheet/update-sheet

        App: ``RequestApi.updateLayoutSheetName`` → ``Observable<BaseBeanBo<Void>>``
        """
        target = "/rest/pvms/web/station/v1/layout/sheet/update-sheet"
        return self._c.request("PUT", target, params=None, json=body)

    def update_login_user_email_phone(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v1/authenticate/v1/modifyuserencontactinfors

        App: ``RequestApi.updateLoginUserEmailPhone`` → ``Observable<BaseEntityBo>``

        Body ``UpdateUserContractParam``: ``code``, ``currentCellPhone``, ``currentEmail``, ``description``, ``identity``, ``isModify``, ``nationCode``, ``newCellPhone``, ``newEmail``, ``proof``, ``scene``, ``roleId``
        """
        target = "/rest/neteco/phoneapp/v1/authenticate/v1/modifyuserencontactinfors"
        return self._c.request("POST", target, params=None, json=body)

    def update_msg_receipt(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v2/fusionsolarbusiness/pushmessage/messageReceipt

        App: ``RequestApi.updateMsgReceipt`` → ``Observable<BaseBeanBo>``
        """
        target = "/rest/neteco/phoneapp/v2/fusionsolarbusiness/pushmessage/messageReceipt"
        return self._c.request("POST", target, params=None, json=body)

    def update_owner_auth(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/dporganizationwebsite/v2/msp/authorization

        App: ``RequestApi.updateOwnerAuth`` → ``Observable<BaseBeanBo<Void>>``

        Body ``OwnerAuthModifyInfo``: ``scopes``, ``stationDn``
        """
        target = "/rest/dp/pvms/dporganizationwebsite/v2/msp/authorization"
        return self._c.request("POST", target, params=None, json=body)

    def update_paymen_period(self, dn: str, vid: str, *, app_id: Any = None, body: Any = None) -> Any:
        """PUT /rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/tariffs/{vid}/payment-period

        App: ``RequestApi.updatePaymenPeriod`` → ``Observable<Boolean>``
        """
        target = "/rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/tariffs/{vid}/payment-period"
        target = target.replace("{dn}", quote(str(dn), safe=""))
        target = target.replace("{vid}", quote(str(vid), safe=""))
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("PUT", target, params=None, json=body, headers=hdrs or None)

    def update_plant_price(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/electricityprice/update-price

        App: ``RequestApi.updatePlantPrice`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/pvms/web/electricityprice/update-price"
        return self._c.request("POST", target, params=None, json=body)

    def update_private_status(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/privacy/v1/privacy/update-agree-status

        App: ``RequestApi.updatePrivateStatus`` → ``Observable<BaseBeanBo<String>>``
        """
        target = "/rest/pvms/web/privacy/v1/privacy/update-agree-status"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def update_private_status_post(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """POST /rest/pvms/web/privacy/v1/privacy/update-agree-status

        App: ``RequestApi.updatePrivateStatusPost`` → ``Observable<BaseBeanBo<String>>``
        """
        target = "/rest/pvms/web/privacy/v1/privacy/update-agree-status"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("POST", target, params=query or None)

    def update_signals(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/config/device/v1/update-signals

        App: ``RequestApi.updateSignals`` → ``Observable<BaseEntityBo<List<UpdatePvResBo>>>``
        """
        target = "/rest/neteco/web/config/device/v1/update-signals"
        return self._c.request("POST", target, params=None, json=body)

    def update_station_roof(self, *, body: Any = None) -> Any:
        """PUT /rest/dp/pvms/station/v1/layout/buildings

        App: ``RequestApi.updateStationRoof`` → ``Observable<BuildingsHandleResult>``
        """
        target = "/rest/dp/pvms/station/v1/layout/buildings"
        return self._c.request("PUT", target, params=None, json=body)

    def update_stations(self, *, body: Any = None) -> Any:
        """PUT /rest/neteco/web/organization/v2/users?ownerAuth=true

        App: ``RequestApi.updateStations`` → ``Observable<BaseResponse<String>>``

        Body ``CreateUserParam``: ``avatarId``, ``boundCompanyList``, ``boundStationList``, ``company``, ``description``, ``email``, ``nationCode``, ``password``, ``phone``, ``role``, ``userId``, ``userName``
        """
        target = "/rest/neteco/web/organization/v2/users?ownerAuth=true"
        return self._c.request("PUT", target, params=None, json=body)

    def update_user_avatar(self, *, user_id: Any = None, file_id: Any = None) -> Any:
        """GET /rest/neteco/web/organization/v2/userext/valid-user-avatar

        App: ``RequestApi.updateUserAvatar`` → ``Observable<BaseEntityBo<Object>>``
        """
        target = "/rest/neteco/web/organization/v2/userext/valid-user-avatar"
        query: list[tuple[str, Any]] = []
        _add(query, "userId", user_id)
        _add(query, "fileId", file_id)
        return self._c.request("GET", target, params=query or None)

    def update_user_info(self, user_id: str, *, body: Any = None) -> Any:
        """PUT /rest/neteco/web/organization/v2/users/{userId}

        App: ``RequestApi.updateUserInfo`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "/rest/neteco/web/organization/v2/users/{userId}"
        target = target.replace("{userId}", quote(str(user_id), safe=""))
        return self._c.request("PUT", target, params=None, json=body)

    def upgrade_activation(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/device/v1/activation/upgrade

        App: ``RequestApi.upgradeActivation`` → ``Observable<BaseBeanBo<String>>``
        """
        target = "/rest/pvms/web/device/v1/activation/upgrade"
        return self._c.request("POST", target, params=None, json=body)

    def user_change_country(self, *, national_code: Any = None) -> Any:
        """PUT rest/dp/uidm/users/v1/user/nationalCode

        App: ``RequestApi.userChangeCountry`` → ``Observable<BaseBeanBo<Object>>``
        """
        target = "rest/dp/uidm/users/v1/user/nationalCode"
        query: list[tuple[str, Any]] = []
        _add(query, "nationalCode", national_code)
        return self._c.request("PUT", target, params=query or None)

    def user_permission_transfer(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/netecoorganizationservice/v2/users/owner/transfer/right

        App: ``RequestApi.userPermissionTransfer`` → ``Observable<ResultCodeBean>``
        """
        target = "/rest/dp/pvms/netecoorganizationservice/v2/users/owner/transfer/right"
        return self._c.request("POST", target, params=None, json=body)

    def user_right(self, user_id: str, *, p_: Any = None) -> Any:
        """GET /rest/neteco/web/organization/v2/users/{userId}/right

        App: ``RequestApi.userRight`` → ``Observable<BaseBeanBo>``
        """
        target = "/rest/neteco/web/organization/v2/users/{userId}/right"
        target = target.replace("{userId}", quote(str(user_id), safe=""))
        query: list[tuple[str, Any]] = []
        _add(query, "_", p_)
        return self._c.request("GET", target, params=query or None)

    def valid_image_code(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/security/v1/prevalidverifycode

        App: ``RequestApi.validImageCode`` → ``Observable<BaseBeanBo<Boolean>>``
        """
        target = "/rest/pvms/web/security/v1/prevalidverifycode"
        return self._c.request("POST", target, params=None, json=body)

    def valid_up_file(self, url: str) -> Any:
        """POST <url>

        App: ``RequestApi.validUpFile`` → ``Observable<BaseBeanBo<Boolean>>``
        """
        target = url
        return self._c.request("POST", target, params=None)


class ChargerEndpoints:
    """Endpoints of ``ChargerHttpServiceApi``."""

    def __init__(self, client: Client):
        self._c = client

    def auth_confirm_auth(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/charger/auth/confirm-auth

        App: ``ChargerHttpServiceApi.u`` → ``Observable<Void>``

        Body ``ConfirmAuthRequest``: ``accountId``, ``authType``, ``dnId``, ``gunNumber``
        """
        target = "/rest/neteco/web/homemgr/v1/charger/auth/confirm-auth"
        return self._c.request("POST", target, params=None, json=body)

    def auth_query_charge_auth_switch(self, *, dn_id: Any = None, gun_number: Any = None) -> Any:
        """GET /rest/neteco/web/homemgr/v1/charger/auth/query-charge-auth-switch

        App: ``ChargerHttpServiceApi.D`` → ``Observable<Map<String, String>>``
        """
        target = "/rest/neteco/web/homemgr/v1/charger/auth/query-charge-auth-switch"
        query: list[tuple[str, Any]] = []
        _add(query, "dnId", dn_id)
        _add(query, "gunNumber", gun_number)
        return self._c.request("GET", target, params=query or None)

    def auth_set_charge_auth_switch(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/charger/auth/set-charge-auth-switch

        App: ``ChargerHttpServiceApi.w`` → ``Observable<Void>``
        """
        target = "/rest/neteco/web/homemgr/v1/charger/auth/set-charge-auth-switch"
        return self._c.request("POST", target, params=None, json=body)

    def challenge_auth_hash(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/device/firstlogin/challenge/auth-hash

        App: ``ChargerHttpServiceApi.I`` → ``Observable<List<Map<String, String>>>``
        """
        target = "/rest/neteco/web/homemgr/v1/device/firstlogin/challenge/auth-hash"
        return self._c.request("POST", target, params=None, json=body)

    def charge_record_export(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/charger/charge-record/export

        App: ``ChargerHttpServiceApi.N`` → ``Observable<db7<ResponseBody>>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/rest/neteco/web/homemgr/v1/charger/charge-record/export"
        return self._c.request("POST", target, params=None, json=body, raw=True)

    def charger_list_charge_record(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v2/charger/list-charge-record

        App: ``ChargerHttpServiceApi.y`` → ``Observable<BaseResponse<ChargeRecordPageBean>>``
        """
        target = "/rest/neteco/web/homemgr/v2/charger/list-charge-record"
        return self._c.request("POST", target, params=None, json=body)

    def config_set_signal(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /rest/neteco/config/device/v1/config/set-signal

        App: ``ChargerHttpServiceApi.L`` → ``Observable<BaseResponse<Void>>``
        """
        target = "/rest/neteco/config/device/v1/config/set-signal"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def create_live_data_subscribe(self, *, body: Any = None) -> Any:
        """POST /rest/dp/pvms/livedata/v1/subscribe

        App: ``ChargerHttpServiceApi.createLiveDataSubscribe`` → ``Observable<LiveDataResultBo>``
        """
        target = "/rest/dp/pvms/livedata/v1/subscribe"
        return self._c.request("POST", target, params=None, json=body)

    def device_charge_livedata(self, *, body: Any = None) -> Any:
        """POST /rest/dp/web/homemgr/v1/charger/device/charge-livedata

        App: ``ChargerHttpServiceApi.B`` → ``Observable<Map<Integer, List<SignalParam>>>``
        """
        target = "/rest/dp/web/homemgr/v1/charger/device/charge-livedata"
        return self._c.request("POST", target, params=None, json=body)

    def device_children_list(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/config/device/v1/children-list

        App: ``ChargerHttpServiceApi.J`` → ``Observable<BaseResponse<List<ChargerDeviceBean>>>``
        """
        target = "/rest/neteco/web/config/device/v1/children-list"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def device_device_list(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/config/device/v1/device-list

        App: ``ChargerHttpServiceApi.a`` → ``Observable<BaseResponse<List<ChargerDeviceBean>>>``
        """
        target = "/rest/neteco/web/config/device/v1/device-list"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def device_get_config_info(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/device/get-config-info

        App: ``ChargerHttpServiceApi.M`` → ``Observable<Map<Integer, List<SignalParam>>>``
        """
        target = "/rest/neteco/web/homemgr/v1/device/get-config-info"
        return self._c.request("POST", target, params=None, json=body)

    def device_get_realtime_info(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/device/get-realtime-info

        App: ``ChargerHttpServiceApi.F`` → ``Observable<Map<Integer, List<SignalParam>>>``
        """
        target = "/rest/neteco/web/homemgr/v1/device/get-realtime-info"
        return self._c.request("POST", target, params=None, json=body)

    def device_query_process_data(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/charger/device/query-process-data

        App: ``ChargerHttpServiceApi.K`` → ``Observable<List<ChargingData>>``
        """
        target = "/rest/neteco/web/homemgr/v1/charger/device/query-process-data"
        return self._c.request("POST", target, params=None, json=body)

    def device_set_config_info(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/device/set-config-info

        App: ``ChargerHttpServiceApi.z`` → ``Observable<Void>``

        Body ``SignalSettingParam``: ``changeValues``, ``dnId``
        """
        target = "/rest/neteco/web/homemgr/v1/device/set-config-info"
        return self._c.request("POST", target, params=None, json=body)

    def device_station_power(self, *, station_dn: Any = None) -> Any:
        """GET /rest/pvms/web/device/v1/station-power

        App: ``ChargerHttpServiceApi.E`` → ``Observable<Map<String, String>>``
        """
        target = "/rest/pvms/web/device/v1/station-power"
        query: list[tuple[str, Any]] = []
        _add(query, "stationDn", station_dn)
        return self._c.request("GET", target, params=query or None)

    def device_sync_device_signals(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/device/v1/sync-device-signals

        App: ``ChargerHttpServiceApi.v`` → ``Observable<BaseResponse<String>>``
        """
        target = "/rest/pvms/web/device/v1/sync-device-signals"
        return self._c.request("POST", target, params=None, json=body)

    def get_alarm_reasons(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/fm/v1/query/csns

        App: ``ChargerHttpServiceApi.getAlarmReasons`` → ``Observable<BaseResponse<List<AlarmNewListEntity>>>``
        """
        target = "/rest/pvms/fm/v1/query/csns"
        return self._c.request("POST", target, params=None, json=body)

    def get_charge_feature(self, *, body: Any = None) -> Any:
        """POST /rest/dp/web/homemgr/v1/charger/device/chargepile-features

        App: ``ChargerHttpServiceApi.getChargeFeature`` → ``Observable<Map<String, Map<String, Boolean>>>``
        """
        target = "/rest/dp/web/homemgr/v1/charger/device/chargepile-features"
        return self._c.request("POST", target, params=None, json=body)

    def get_charge_status(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/charger/status/charge-status

        App: ``ChargerHttpServiceApi.getChargeStatus`` → ``Observable<Map<String, Integer>>``
        """
        target = "/rest/neteco/web/homemgr/v1/charger/status/charge-status"
        return self._c.request("POST", target, params=None, json=body)

    def plan_config_plan(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/charger/plan/config-plan

        App: ``ChargerHttpServiceApi.H`` → ``Observable<Void>``

        Body ``ChargingPlanRequest``: ``accountId``, ``dnId``
        """
        target = "/rest/neteco/web/homemgr/v1/charger/plan/config-plan"
        return self._c.request("POST", target, params=None, json=body)

    def plan_next_trip(self, *, dn_id: Any = None) -> Any:
        """GET /rest/neteco/web/homemgr/v1/charger/plan/next-trip

        App: ``ChargerHttpServiceApi.t`` → ``Observable<BaseResponse<NextTripInfoBean>>``
        """
        target = "/rest/neteco/web/homemgr/v1/charger/plan/next-trip"
        query: list[tuple[str, Any]] = []
        _add(query, "dnId", dn_id)
        return self._c.request("GET", target, params=query or None)

    def plan_next_trip_2(self, *, dn_id: Any = None, next_trip_time: Any = None, charging_energy: Any = None, account_id: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/charger/plan/next-trip

        App: ``ChargerHttpServiceApi.A`` → ``Observable<BaseResponse<Void>>``
        """
        target = "/rest/neteco/web/homemgr/v1/charger/plan/next-trip"
        query: list[tuple[str, Any]] = []
        _add(query, "dnId", dn_id)
        _add(query, "nextTripTime", next_trip_time)
        _add(query, "chargingEnergy", charging_energy)
        _add(query, "accountId", account_id)
        return self._c.request("POST", target, params=query or None)

    def plan_query_plan(self, *, dn_id: Any = None) -> Any:
        """GET /rest/neteco/web/homemgr/v1/charger/plan/query-plan

        App: ``ChargerHttpServiceApi.G`` → ``Observable<ChargingPlanResponse>``
        """
        target = "/rest/neteco/web/homemgr/v1/charger/plan/query-plan"
        query: list[tuple[str, Any]] = []
        _add(query, "dnId", dn_id)
        return self._c.request("GET", target, params=query or None)

    def query_alarm_new_list(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/fm/v1/query

        App: ``ChargerHttpServiceApi.queryAlarmNewList`` → ``Observable<BaseResponse<AlarmNewBaseEntity>>``

        Body ``AlarmNewQuestParam``: ``alarmName``, ``companyDn``, ``csns``, ``dataType``, ``domainType``, ``meName``, ``nativeMeDn``, ``nativeMoDn``, ``occurUTC``, ``pageNo``, ``pageSize``, ``severity``
        """
        target = "/rest/pvms/fm/v1/query"
        return self._c.request("POST", target, params=None, json=body)

    def query_live_data_support(self, *, domain_dn: Any = None, feature_id: Any = None) -> Any:
        """GET /rest/dp/pvms/livedata/v1/support

        App: ``ChargerHttpServiceApi.queryLiveDataSupport`` → ``Observable<Boolean>``
        """
        target = "/rest/dp/pvms/livedata/v1/support"
        query: list[tuple[str, Any]] = []
        _add(query, "domainDn", domain_dn)
        _add(query, "featureId", feature_id)
        return self._c.request("GET", target, params=query or None)

    def query_share_user_device_list(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dp/pvms/charge/v1/share-devices

        App: ``ChargerHttpServiceApi.queryShareUserDeviceList`` → ``Observable<OnlyDataBaseBean<List<ShareUserDeviceBean>>>``
        """
        target = "/rest/dp/pvms/charge/v1/share-devices"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def scene_enable_work_scene(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/trialuse/v1/scene/enable-work-scene

        App: ``ChargerHttpServiceApi.o`` → ``Observable<EnableWorkSceneBean>``
        """
        target = "/rest/pvms/web/trialuse/v1/scene/enable-work-scene"
        return self._c.request("POST", target, params=None, json=body)

    def scene_precautions_info(self, *, scene: Any = None, dn_id: Any = None) -> Any:
        """GET /rest/pvms/web/trialuse/v1/scene/precautions-info

        App: ``ChargerHttpServiceApi.C`` → ``Observable<InstructionDialogBean>``
        """
        target = "/rest/pvms/web/trialuse/v1/scene/precautions-info"
        query: list[tuple[str, Any]] = []
        _add(query, "scene", scene)
        _add(query, "dnId", dn_id)
        return self._c.request("GET", target, params=query or None)

    def scene_work_scene_status(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/trialuse/v1/scene/work-scene-status

        App: ``ChargerHttpServiceApi.s`` → ``Observable<WorkSceneStatusBean>``
        """
        target = "/rest/pvms/web/trialuse/v1/scene/work-scene-status"
        return self._c.request("POST", target, params=None, json=body)

    def start_charge(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/charger/charge/start-charge

        App: ``ChargerHttpServiceApi.startCharge`` → ``Observable<Void>``

        Body ``StartChargeParamsRequest``: ``accountId``, ``dnId``, ``gunNumber``
        """
        target = "/rest/neteco/web/homemgr/v1/charger/charge/start-charge"
        return self._c.request("POST", target, params=None, json=body)

    def stop_charge(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/web/homemgr/v1/charger/charge/stop-charge

        App: ``ChargerHttpServiceApi.stopCharge`` → ``Observable<Void>``

        Body ``StopChargeParamsRequest``: ``dnId``, ``gunNumber``, ``orderNumber``, ``serialNumber``
        """
        target = "/rest/neteco/web/homemgr/v1/charger/charge/stop-charge"
        return self._c.request("POST", target, params=None, json=body)

    def sysabout_sys_aboutinfo(self, *, new_category: Any = None) -> Any:
        """GET /rest/pvms/web/sysparamset/v1/sysabout/sys-aboutinfo

        App: ``ChargerHttpServiceApi.x`` → ``Observable<BaseResponse<List<ContactBean>>>``
        """
        target = "/rest/pvms/web/sysparamset/v1/sysabout/sys-aboutinfo"
        query: list[tuple[str, Any]] = []
        _add(query, "newCategory", new_category)
        return self._c.request("GET", target, params=query or None)


class ChargerStationEndpoints:
    """Endpoints of ``ChargerStationServiceHttpApi``."""

    def __init__(self, client: Client):
        self._c = client

    def overview_energy_balance(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/homemgr/station/v1/overview/energy-balance

        App: ``ChargerStationServiceHttpApi.c`` → ``Observable<BaseResponse<StationEnergyManageBean>>``
        """
        target = "/rest/neteco/web/homemgr/station/v1/overview/energy-balance"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def overview_energy_balance_2(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/web/homemgr/station/v2/overview/energy-balance

        App: ``ChargerStationServiceHttpApi.d`` → ``Observable<BaseResponse<StationEnergyManageBean>>``
        """
        target = "/rest/neteco/web/homemgr/station/v2/overview/energy-balance"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def overview_energy_balance_3(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v3/overview/energy-balance

        App: ``ChargerStationServiceHttpApi.a`` → ``Observable<BaseResponse<StationEnergyManageBean>>``
        """
        target = "/rest/pvms/web/station/v3/overview/energy-balance"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def overview_one_station_income_chart(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/overview/one-station-income-chart

        App: ``ChargerStationServiceHttpApi.b`` → ``Observable<StationKpiCharIncomeDataBean>``
        """
        target = "/rest/pvms/web/station/v1/overview/one-station-income-chart"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_home_station_social_contribution(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/station/social-contribution

        App: ``ChargerStationServiceHttpApi.queryHomeStationSocialContribution`` → ``Observable<BaseResponse<StationContributionBean>>``
        """
        target = "/rest/pvms/web/station/v1/station/social-contribution"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_one_station_real_kpi(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/overview/station-real-kpi

        App: ``ChargerStationServiceHttpApi.queryOneStationRealKpi`` → ``Observable<BaseResponse<StationRealKpiBean>>``
        """
        target = "/rest/pvms/web/station/v1/overview/station-real-kpi"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_detail_real_kpi_chart(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/web/report/v1/station/home-station-kpi-chart

        App: ``ChargerStationServiceHttpApi.queryStationDetailRealKpiChart`` → ``Observable<BaseResponse<StationKpiCharDataBean>>``

        Body ``StationKpiChartArgBean``: ``moList``, ``showNegativeRevenue``, ``statDim``, ``statTime``, ``statType``, ``timeZone``, ``timeZoneStr``, ``code``, ``name``
        """
        target = "/rest/pvms/web/report/v1/station/home-station-kpi-chart"
        return self._c.request("POST", target, params=None, json=body)

    def query_station_energy_balance(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v1/overview/energy-balance

        App: ``ChargerStationServiceHttpApi.queryStationEnergyBalance`` → ``Observable<BaseResponse<StationEnergyManageBean>>``
        """
        target = "/rest/pvms/web/station/v1/overview/energy-balance"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def query_station_energy_balance_v2(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/pvms/web/station/v2/overview/energy-balance

        App: ``ChargerStationServiceHttpApi.queryStationEnergyBalanceV2`` → ``Observable<BaseResponse<StationEnergyManageBean>>``
        """
        target = "/rest/pvms/web/station/v2/overview/energy-balance"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)


class ConfigEndpoints:
    """Endpoints of ``ConfigServiceApi``."""

    def __init__(self, client: Client):
        self._c = client

    def get_common_info_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_common_info.asp

        App: ``ConfigServiceApi.i`` → ``Observable<String>``
        """
        target = "/get_common_info.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_common_info_asp_2(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_common_info.asp

        App: ``ConfigServiceApi.j`` → ``Observable<String>``
        """
        target = "/get_common_info.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_intelligent_power_config_asp(self, *, type: Any = None) -> Any:
        """GET /get_intelligent_power_config.asp

        App: ``ConfigServiceApi.d`` → ``Observable<String>``
        """
        target = "/get_intelligent_power_config.asp"
        query: list[tuple[str, Any]] = []
        _add(query, "type", type)
        return self._c.request("GET", target, params=query or None)

    def get_monitor_service_status_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_monitor_service_status.asp

        App: ``ConfigServiceApi.f`` → ``Observable<ServerStatusBean>``
        """
        target = "/get_monitor_service_status.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_open_site_finish_flag_asp(self) -> Any:
        """GET /get_open_site_finish_flag.asp

        App: ``ConfigServiceApi.b`` → ``Observable<BaseResponse<Integer>>``
        """
        target = "/get_open_site_finish_flag.asp"
        return self._c.request("GET", target, params=None)

    def get_open_site_info_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_open_site_info.asp

        App: ``ConfigServiceApi.g`` → ``Observable<String>``
        """
        target = "/get_open_site_info.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_setup_info_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None, form: dict[str, Any] | None = None) -> Any:
        """POST /get_setup_info.asp

        App: ``ConfigServiceApi.e`` → ``Observable<String>``
        """
        target = "/get_setup_info.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=query or None, data=data or None)

    def get_version_info_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_version_info.asp

        App: ``ConfigServiceApi.h`` → ``Observable<String>``
        """
        target = "/get_version_info.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def set_monitor_info_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /set_monitor_info.asp

        App: ``ConfigServiceApi.a`` → ``Observable<String>``
        """
        target = "/set_monitor_info.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def set_signals_info_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /set_signals_info.asp

        App: ``ConfigServiceApi.c`` → ``Observable<String>``
        """
        target = "/set_signals_info.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)


class DeviceEndpoints:
    """Endpoints of ``DeviceServiceApi``."""

    def __init__(self, client: Client):
        self._c = client

    def newsite_subnet_tree(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/phoneapp/v1/newsite/subnet-tree

        App: ``DeviceServiceApi.a`` → ``Observable<BaseResponse<NetetcoDeviceInfo>>``
        """
        target = "/rest/neteco/phoneapp/v1/newsite/subnet-tree"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def ota_upgrade_tasks_query_type_wait_confirm(self) -> Any:
        """GET /rest/dp/ota/v1/upgrade-tasks?queryType=waitConfirm

        App: ``DeviceServiceApi.c`` → ``Observable<BaseResponse<List<NetecoOtaDeviceUpgradeTask>>>``
        """
        target = "/rest/dp/ota/v1/upgrade-tasks?queryType=waitConfirm"
        return self._c.request("GET", target, params=None)

    def signal_sampling_signal(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/monitor/v1/signal/sampling-signal

        App: ``DeviceServiceApi.f`` → ``Observable<BaseResponse<NetecoDeviceKpiResult>>``
        """
        target = "/rest/neteco/monitor/v1/signal/sampling-signal"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def signal_sampling_signal_2(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v1/powermate/device/signal/sampling-signal

        App: ``DeviceServiceApi.g`` → ``Observable<BaseResponse<NetecoDeviceKpiResult>>``
        """
        target = "/rest/neteco/phoneapp/v1/powermate/device/signal/sampling-signal"
        return self._c.request("POST", target, params=None, json=body)

    def sunshine_search_register_info(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/phoneapp/v1/powermate/device/sunshine/search-register-info

        App: ``DeviceServiceApi.d`` → ``Observable<BaseResponse<NetecoRegisterInfo>>``
        """
        target = "/rest/neteco/phoneapp/v1/powermate/device/sunshine/search-register-info"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def sunshine_verify_register_info(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/phoneapp/v2/commonbusiness/sunshine/verify-register-info

        App: ``DeviceServiceApi.b`` → ``Observable<BaseResponse<NetecoEsnInfo>>``
        """
        target = "/rest/neteco/phoneapp/v2/commonbusiness/sunshine/verify-register-info"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def upgradetask_tasks(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/neteco/swm/v1/upgradetask/tasks

        App: ``DeviceServiceApi.e`` → ``Observable<NetecoQueryOtaDevUpgradeTaskResult>``
        """
        target = "/rest/neteco/swm/v1/upgradetask/tasks"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)


class DownloadApkEndpoints:
    """Endpoints of ``DownloadApkApi``."""

    def __init__(self, client: Client):
        self._c = client

    def download_apk(self, url: str, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET <url>

        App: ``DownloadApkApi.downloadAPK`` → ``Observable<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = url
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None, raw=True)


class DpCloudUserEndpoints:
    """Endpoints of ``DpCloudUserServiceApi``."""

    def __init__(self, client: Client):
        self._c = client

    def users_accountinfo(self) -> Any:
        """GET /rest/dpcloud/usermgnt/er/v1/users/accountinfo

        App: ``DpCloudUserServiceApi.c`` → ``Observable<DpResponseBean<EnergyUserBean>>``
        """
        target = "/rest/dpcloud/usermgnt/er/v1/users/accountinfo"
        return self._c.request("GET", target, params=None)

    def users_basicprofile(self) -> Any:
        """GET /rest/dpcloud/usermgnt/er/v1/users/basicprofile

        App: ``DpCloudUserServiceApi.b`` → ``Observable<DpResponseBean<UniAccountBaseInfoBean>>``
        """
        target = "/rest/dpcloud/usermgnt/er/v1/users/basicprofile"
        return self._c.request("GET", target, params=None)

    def users_personalinfo(self) -> Any:
        """GET /rest/dpcloud/usermgnt/er/v1/users/personalinfo

        App: ``DpCloudUserServiceApi.a`` → ``Observable<DpResponseBean<UniAccountPersonInfoBean>>``
        """
        target = "/rest/dpcloud/usermgnt/er/v1/users/personalinfo"
        return self._c.request("GET", target, params=None)


class FcomAlarmEndpoints:
    """Endpoints of ``FcomAlarmServiceApi``."""

    def __init__(self, client: Client):
        self._c = client

    def fm_query(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/fm/v1/query

        App: ``FcomAlarmServiceApi.a`` → ``Observable<BaseResponse<AlarmNewBaseEntity>>``

        Body ``AlarmNewQuestParam``: ``alarmName``, ``companyDn``, ``csns``, ``dataType``, ``domainType``, ``meName``, ``nativeMeDn``, ``nativeMoDn``, ``occurUTC``, ``pageNo``, ``pageSize``, ``severity``
        """
        target = "/rest/pvms/fm/v1/query"
        return self._c.request("POST", target, params=None, json=body)

    def query_alarms(self, *, body: Any = None) -> Any:
        """POST /rest/dp/unifm/dpunifmservice/v1/auth/alarm/query/alarms

        App: ``FcomAlarmServiceApi.c`` → ``Observable<BaseResponse<AlarmNewBaseEntity>>``

        Body ``AlarmNewQuestParam``: ``alarmName``, ``companyDn``, ``csns``, ``dataType``, ``domainType``, ``meName``, ``nativeMeDn``, ``nativeMoDn``, ``occurUTC``, ``pageNo``, ``pageSize``, ``severity``
        """
        target = "/rest/dp/unifm/dpunifmservice/v1/auth/alarm/query/alarms"
        return self._c.request("POST", target, params=None, json=body)

    def query_csns(self, *, body: Any = None) -> Any:
        """POST /rest/pvms/fm/v1/query/csns

        App: ``FcomAlarmServiceApi.b`` → ``Observable<BaseResponse<List<AlarmNewListEntity>>>``
        """
        target = "/rest/pvms/fm/v1/query/csns"
        return self._c.request("POST", target, params=None, json=body)

    def query_detail(self, *, body: Any = None) -> Any:
        """POST /rest/dp/unifm/dpunifmservice/v1/auth/alarm/query/detail

        App: ``FcomAlarmServiceApi.d`` → ``Observable<BaseResponse<List<AlarmNewListEntity>>>``
        """
        target = "/rest/dp/unifm/dpunifmservice/v1/auth/alarm/query/detail"
        return self._c.request("POST", target, params=None, json=body)


class FileManagerEndpoints:
    """Endpoints of ``FileManagerServiceApi``."""

    def __init__(self, client: Client):
        self._c = client

    def a(self, url: str) -> Any:
        """GET <url>

        App: ``FileManagerServiceApi.a`` → ``Observable<db7<ResponseBody>>``

        Returns the raw :class:`requests.Response`.
        """
        target = url
        return self._c.request("GET", target, params=None, raw=True)


class FunctionRequestEndpoints:
    """Endpoints of ``FunctionRequestApi``."""

    def __init__(self, client: Client):
        self._c = client

    def service_config(self, *, support_whitelist: Any = None, app_id: Any = None) -> Any:
        """GET /rest/dp/pvms/app/v1/service/config

        App: ``FunctionRequestApi.c`` → ``Observable<FunctionResponse<List<FunctionGroupBean>>>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/rest/dp/pvms/app/v1/service/config"
        query: list[tuple[str, Any]] = []
        _add(query, "supportWhitelist", support_whitelist)
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("GET", target, params=query or None, headers=hdrs or None, raw=True)

    def service_config_2(self, *, app_id: Any = None) -> Any:
        """GET /rest/dp/pvms/app/v2/service/config

        App: ``FunctionRequestApi.a`` → ``Observable<FunctionResponse<List<FunctionGroupBean>>>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/rest/dp/pvms/app/v2/service/config"
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("GET", target, params=None, headers=hdrs or None, raw=True)

    def service_config_3(self, *, app_id: Any = None) -> Any:
        """GET /rest/dp/pvms/app/v3/service/config

        App: ``FunctionRequestApi.b`` → ``Observable<FunctionResponse<List<FunctionGroupBean>>>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/rest/dp/pvms/app/v3/service/config"
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        return self._c.request("GET", target, params=None, headers=hdrs or None, raw=True)


class GeneralEndpoints:
    """Endpoints of ``GeneralServiceApi``."""

    def __init__(self, client: Client):
        self._c = client

    def app_msgtoken(self, *, body: Any = None) -> Any:
        """DELETE /rest/neteco/dppush/v1/app/msgtoken

        App: ``GeneralServiceApi.c`` → ``Observable<BaseResponse<Object>>``
        """
        target = "/rest/neteco/dppush/v1/app/msgtoken"
        return self._c.request("DELETE", target, params=None, json=body)

    def app_msgtoken_2(self, *, body: Any = None) -> Any:
        """DELETE /rest/neteco/dppush/v1/app/msgtoken

        App: ``GeneralServiceApi.c`` → ``Observable<BaseResponse<Object>>``
        """
        target = "/rest/neteco/dppush/v1/app/msgtoken"
        return self._c.request("DELETE", target, params=None, json=body)

    def app_msgtoken_3(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/dppush/v1/app/msgtoken

        App: ``GeneralServiceApi.b`` → ``Observable<BaseResponse<Object>>``
        """
        target = "/rest/neteco/dppush/v1/app/msgtoken"
        return self._c.request("POST", target, params=None, json=body)

    def app_msgtoken_4(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/dppush/v1/app/msgtoken

        App: ``GeneralServiceApi.b`` → ``Observable<BaseResponse<Object>>``
        """
        target = "/rest/neteco/dppush/v1/app/msgtoken"
        return self._c.request("POST", target, params=None, json=body)

    def authenticate_gettopic(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v1/authenticate/v1/gettopic

        App: ``GeneralServiceApi.e`` → ``Observable<BaseResponse<MQTTBean>>``
        """
        target = "/rest/neteco/phoneapp/v1/authenticate/v1/gettopic"
        return self._c.request("POST", target, params=None, json=body)

    def authenticate_gettopic_2(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v1/authenticate/v1/gettopic

        App: ``GeneralServiceApi.e`` → ``Observable<BaseResponse<MQTTBean>>``
        """
        target = "/rest/neteco/phoneapp/v1/authenticate/v1/gettopic"
        return self._c.request("POST", target, params=None, json=body)

    def commonbusiness_get_network_management_env_infors(self) -> Any:
        """GET /rest/neteco/phoneapp/v2/commonbusiness/getNetworkManagementEnvInfors

        App: ``GeneralServiceApi.i`` → ``Observable<BaseResponse<NetecoServerInfo>>``
        """
        target = "/rest/neteco/phoneapp/v2/commonbusiness/getNetworkManagementEnvInfors"
        return self._c.request("GET", target, params=None)

    def d(self, url: str) -> Any:
        """GET <url>

        App: ``GeneralServiceApi.d`` → ``Observable<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = url
        return self._c.request("GET", target, params=None, raw=True)

    def device_info_device_id(self, device_id: str) -> Any:
        """DELETE /rest/dp/mp/mp-app/v1/device-info/{device_id}

        App: ``GeneralServiceApi.a`` → ``Observable<BaseResponse<Object>>``
        """
        target = "/rest/dp/mp/mp-app/v1/device-info/{device_id}"
        target = target.replace("{device_id}", quote(str(device_id), safe=""))
        return self._c.request("DELETE", target, params=None)

    def device_info_device_id_2(self, device_id: str) -> Any:
        """DELETE /rest/dp/mp/mp-app/v1/device-info/{device_id}

        App: ``GeneralServiceApi.a`` → ``Observable<BaseResponse<Object>>``
        """
        target = "/rest/dp/mp/mp-app/v1/device-info/{device_id}"
        target = target.replace("{device_id}", quote(str(device_id), safe=""))
        return self._c.request("DELETE", target, params=None)

    def env_deploy_location(self) -> Any:
        """GET /rest/dp/organization/v5/env/deploy-location

        App: ``GeneralServiceApi.g`` → ``Observable<NetecoDeployLocation>``
        """
        target = "/rest/dp/organization/v5/env/deploy-location"
        return self._c.request("GET", target, params=None)

    def mp_app_device_info(self, *, body: Any = None) -> Any:
        """POST /rest/dp/mp/mp-app/v1/device-info

        App: ``GeneralServiceApi.f`` → ``Observable<BaseResponse<Object>>``
        """
        target = "/rest/dp/mp/mp-app/v1/device-info"
        return self._c.request("POST", target, params=None, json=body)

    def mp_app_device_info_2(self, *, body: Any = None) -> Any:
        """POST /rest/dp/mp/mp-app/v1/device-info

        App: ``GeneralServiceApi.f`` → ``Observable<BaseResponse<Object>>``
        """
        target = "/rest/dp/mp/mp-app/v1/device-info"
        return self._c.request("POST", target, params=None, json=body)

    def security_install_language(self) -> Any:
        """GET /rest/netecophoneappservice/powermate/security/v1/install-language

        App: ``GeneralServiceApi.h`` → ``Observable<BaseResponse<String>>``
        """
        target = "/rest/netecophoneappservice/powermate/security/v1/install-language"
        return self._c.request("GET", target, params=None)


class IPackageEndpoints:
    """Endpoints of ``IPackageApi``."""

    def __init__(self, client: Client):
        self._c = client

    def houp_search(self, *, zone_id: Any = None, body: Any = None) -> Any:
        """POST /rest/dp/cloud/v1/upgrade/houp/search

        App: ``IPackageApi.a`` → ``Observable<PackageSearchResp>``
        """
        target = "/rest/dp/cloud/v1/upgrade/houp/search"
        hdrs: dict[str, str] = {}
        if zone_id is not None:
            hdrs["zone-id"] = str(zone_id)
        return self._c.request("POST", target, params=None, json=body, headers=hdrs or None)

    def lifecycle_config(self, *, config_key: Any = None, zone_id: Any = None) -> Any:
        """GET /rest/dp/iotdm/lifecycle/v1/config

        App: ``IPackageApi.b`` → ``Observable<ConfigInfo>``
        """
        target = "/rest/dp/iotdm/lifecycle/v1/config"
        query: list[tuple[str, Any]] = []
        _add(query, "configKey", config_key)
        hdrs: dict[str, str] = {}
        if zone_id is not None:
            hdrs["zone-id"] = str(zone_id)
        return self._c.request("GET", target, params=query or None, headers=hdrs or None)


class MonitorEndpoints:
    """Endpoints of ``MonitorServiceApi``."""

    def __init__(self, client: Client):
        self._c = client

    def get_app_res_descript_string_asp(self, *, index: Any = None) -> Any:
        """GET /get_app_res_descript_string.asp

        App: ``MonitorServiceApi.c`` → ``Observable<db7<String>>``
        """
        target = "/get_app_res_descript_string.asp"
        query: list[tuple[str, Any]] = []
        _add(query, "index", index)
        return self._c.request("GET", target, params=query or None)

    def get_business_monitor_info_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_business_monitor_info.asp

        App: ``MonitorServiceApi.d`` → ``Observable<String>``
        """
        target = "/get_business_monitor_info.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_fault_log_info_asp(self) -> Any:
        """POST /get_fault_log_info.asp

        App: ``MonitorServiceApi.g`` → ``Observable<FaultDevInfoResBean>``
        """
        target = "/get_fault_log_info.asp"
        return self._c.request("POST", target, params=None)

    def get_home_status_info_asp(self) -> Any:
        """GET /get_home_status_info.asp

        App: ``MonitorServiceApi.e`` → ``Observable<String>``
        """
        target = "/get_home_status_info.asp"
        return self._c.request("GET", target, params=None)

    def get_monitor_info_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_monitor_info.asp

        App: ``MonitorServiceApi.b`` → ``Observable<String>``
        """
        target = "/get_monitor_info.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_monitor_info_by_para_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_monitor_info_by_para.asp

        App: ``MonitorServiceApi.a`` → ``Observable<String>``
        """
        target = "/get_monitor_info_by_para.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)


class PlatformEndpoints:
    """Endpoints of ``PlatformServiceApi``."""

    def __init__(self, client: Client):
        self._c = client

    def action_export_history_file(self, *, file_type: Any = None, form: dict[str, Any] | None = None) -> Any:
        """POST /action/exportHistoryFile

        App: ``PlatformServiceApi.C`` → ``Observable<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/action/exportHistoryFile"
        data: dict[str, Any] = dict(form or {})
        if file_type is not None:
            data["FileType"] = file_type
        return self._c.request("POST", target, params=None, data=data or None, raw=True)

    def action_get_monitor_func_config(self) -> Any:
        """POST /action/getMonitorFuncConfig

        App: ``PlatformServiceApi.e`` → ``Observable<Object>``
        """
        target = "/action/getMonitorFuncConfig"
        return self._c.request("POST", target, params=None)

    def action_set_time_info(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /action/setTimeInfo

        App: ``PlatformServiceApi.r`` → ``Observable<db7<String>>``
        """
        target = "/action/setTimeInfo"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def action_set_time_zone(self, *, zone_index: Any = None, dst_enable: Any = None, form: dict[str, Any] | None = None) -> Any:
        """POST /action/setTimeZone

        App: ``PlatformServiceApi.o`` → ``Observable<db7<String>>``
        """
        target = "/action/setTimeZone"
        data: dict[str, Any] = dict(form or {})
        if zone_index is not None:
            data["zoneIndex"] = zone_index
        if dst_enable is not None:
            data["dstEnable"] = dst_enable
        return self._c.request("POST", target, params=None, data=data or None)

    def action_upload_crl_file_module_type_5_bin_module_id_28(self, *, body: Any = None) -> Any:
        """POST /action/uploadCRLFile?moduleType=5&binModuleId=28

        App: ``PlatformServiceApi.u`` → ``Observable<db7<String>>``
        """
        target = "/action/uploadCRLFile?moduleType=5&binModuleId=28"
        return self._c.request("POST", target, params=None, json=body)

    def action_upload_differential_file(self, *, file_name: Any = None, body: Any = None) -> Any:
        """POST /action/uploadDifferentialFile

        App: ``PlatformServiceApi.d`` → ``Observable<db7<String>>``
        """
        target = "/action/uploadDifferentialFile"
        query: list[tuple[str, Any]] = []
        _add(query, "FileName", file_name)
        return self._c.request("POST", target, params=query or None, json=body)

    def action_upload_file(self, *, body: Any = None) -> Any:
        """POST /action/uploadFile

        App: ``PlatformServiceApi.B`` → ``Observable<db7<String>>``
        """
        target = "/action/uploadFile"
        return self._c.request("POST", target, params=None, json=body)

    def action_upload_file_2(self, *, body: Any = None) -> Any:
        """POST /action/uploadFile

        App: ``PlatformServiceApi.x`` → ``Observable<db7<String>>``
        """
        target = "/action/uploadFile"
        return self._c.request("POST", target, params=None, json=body)

    def action_upload_neteco_ca_file(self, *, body: Any = None) -> Any:
        """POST /action/uploadNetecoCAFile

        App: ``PlatformServiceApi.s`` → ``Observable<db7<String>>``
        """
        target = "/action/uploadNetecoCAFile"
        return self._c.request("POST", target, params=None, json=body)

    def action_upload_unifiedfile(self, *, body: Any = None) -> Any:
        """POST /action/uploadUnifiedfile

        App: ``PlatformServiceApi.j`` → ``Observable<db7<String>>``
        """
        target = "/action/uploadUnifiedfile"
        return self._c.request("POST", target, params=None, json=body)

    def clear_export_info_asp(self, *, user: Any = None) -> Any:
        """GET /clear_export_info.asp

        App: ``PlatformServiceApi.h`` → ``Observable<db7<String>>``
        """
        target = "/clear_export_info.asp"
        query: list[tuple[str, Any]] = []
        _add(query, "user", user)
        return self._c.request("GET", target, params=query or None)

    def file(self, file: str) -> Any:
        """GET /{file}

        App: ``PlatformServiceApi.A`` → ``Observable<db7<ResponseBody>>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/{file}"
        target = target.replace("{file}", quote(str(file), safe=""))
        return self._c.request("GET", target, params=None, raw=True)

    def file_2(self, file: str) -> Any:
        """GET /{file}

        App: ``PlatformServiceApi.w`` → ``Observable<db7<ResponseBody>>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/{file}"
        target = target.replace("{file}", quote(str(file), safe=""))
        return self._c.request("GET", target, params=None, raw=True)

    def get_app_software_version_asp(self) -> Any:
        """GET /get_app_software_version.asp

        App: ``PlatformServiceApi.i`` → ``Observable<String>``
        """
        target = "/get_app_software_version.asp"
        return self._c.request("GET", target, params=None)

    def get_cert_info_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_cert_info.asp

        App: ``PlatformServiceApi.F`` → ``Observable<db7<String>>``
        """
        target = "/get_cert_info.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_common_info_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /get_common_info.asp

        App: ``PlatformServiceApi.a`` → ``Observable<db7<String>>``
        """
        target = "/get_common_info.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def get_data_export_tarname_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_data_export_tarname.asp

        App: ``PlatformServiceApi.g`` → ``Observable<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/get_data_export_tarname.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None, raw=True)

    def get_elable_info_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_elable_info.asp

        App: ``PlatformServiceApi.D`` → ``Observable<db7<String>>``
        """
        target = "/get_elable_info.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_elable_tip_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_elable_tip.asp

        App: ``PlatformServiceApi.n`` → ``Observable<db7<String>>``
        """
        target = "/get_elable_tip.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_export_info_asp(self, *, filetype: Any = None, cmd_id: Any = None) -> Any:
        """GET /get_export_info.asp

        App: ``PlatformServiceApi.p`` → ``Observable<db7<String>>``
        """
        target = "/get_export_info.asp"
        query: list[tuple[str, Any]] = []
        _add(query, "filetype", filetype)
        _add(query, "cmdId", cmd_id)
        return self._c.request("GET", target, params=query or None)

    def get_export_start_asp(self, *, filetype: Any = None) -> Any:
        """GET /get_export_start.asp

        App: ``PlatformServiceApi.l`` → ``Observable<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/get_export_start.asp"
        query: list[tuple[str, Any]] = []
        _add(query, "filetype", filetype)
        return self._c.request("GET", target, params=query or None, raw=True)

    def get_export_start_asp_2(self, *, filetype: Any = None, form: dict[str, Any] | None = None) -> Any:
        """POST /get_export_start.asp

        App: ``PlatformServiceApi.q`` → ``Observable<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/get_export_start.asp"
        data: dict[str, Any] = dict(form or {})
        if filetype is not None:
            data["filetype"] = filetype
        return self._c.request("POST", target, params=None, data=data or None, raw=True)

    def get_mib_export_tarname_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_mib_export_tarname.asp

        App: ``PlatformServiceApi.v`` → ``Observable<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/get_mib_export_tarname.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None, raw=True)

    def get_monitor_config_info_asp(self) -> Any:
        """GET /get_monitor_config_info.asp

        App: ``PlatformServiceApi.z`` → ``Observable<String>``
        """
        target = "/get_monitor_config_info.asp"
        return self._c.request("GET", target, params=None)

    def get_monitor_info_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /get_monitor_info.asp

        App: ``PlatformServiceApi.b`` → ``Observable<db7<String>>``
        """
        target = "/get_monitor_info.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def get_signal_value(self, *, type: Any = None, para1: Any = None, para2: Any = None, form: dict[str, Any] | None = None) -> Any:
        """POST /get_signal_value.asp

        App: ``PlatformServiceApi.getSignalValue`` → ``Observable<db7<String>>``
        """
        target = "/get_signal_value.asp"
        data: dict[str, Any] = dict(form or {})
        if type is not None:
            data["type"] = type
        if para1 is not None:
            data["para1"] = para1
        if para2 is not None:
            data["para2"] = para2
        return self._c.request("POST", target, params=None, data=data or None)

    def get_site_info(self, *, type_id: Any = None, form: dict[str, Any] | None = None) -> Any:
        """POST /get_site_info.asp

        App: ``PlatformServiceApi.getSiteInfo`` → ``Observable<db7<String>>``
        """
        target = "/get_site_info.asp"
        data: dict[str, Any] = dict(form or {})
        if type_id is not None:
            data["typeId"] = type_id
        return self._c.request("POST", target, params=None, data=data or None)

    def get_start_export_file_with_attribute_asp(self, *, filetype: Any = None, para: Any = None, form: dict[str, Any] | None = None) -> Any:
        """POST /get_start_export_file_with_attribute.asp

        App: ``PlatformServiceApi.E`` → ``Observable<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/get_start_export_file_with_attribute.asp"
        data: dict[str, Any] = dict(form or {})
        if filetype is not None:
            data["filetype"] = filetype
        if para is not None:
            data["para"] = para
        return self._c.request("POST", target, params=None, data=data or None, raw=True)

    def get_sys_time_info_asp(self) -> Any:
        """POST /get_sys_time_info.asp

        App: ``PlatformServiceApi.c`` → ``Observable<db7<String>>``
        """
        target = "/get_sys_time_info.asp"
        return self._c.request("POST", target, params=None)

    def get_sys_timezone_asp(self) -> Any:
        """POST /get_sys_timezone.asp

        App: ``PlatformServiceApi.y`` → ``Observable<db7<String>>``
        """
        target = "/get_sys_timezone.asp"
        return self._c.request("POST", target, params=None)

    def get_update_info_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_update_info.asp

        App: ``PlatformServiceApi.t`` → ``Observable<db7<String>>``
        """
        target = "/get_update_info.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_update_info_ex_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_update_info_ex.asp

        App: ``PlatformServiceApi.f`` → ``Observable<db7<String>>``
        """
        target = "/get_update_info_ex.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_version_info_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /get_version_info.asp

        App: ``PlatformServiceApi.m`` → ``Observable<db7<String>>``
        """
        target = "/get_version_info.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def pre_update_prepare_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /pre_update_prepare.asp

        App: ``PlatformServiceApi.k`` → ``Observable<String>``
        """
        target = "/pre_update_prepare.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)


class SaasLoginEndpoints:
    """Endpoints of ``SaasLoginServiceApi``."""

    def __init__(self, client: Client):
        self._c = client

    def get_type(self, type: str) -> Any:
        """GET /rest/dp/organization/v5/statement/get/{type}

        App: ``SaasLoginServiceApi.h`` → ``Observable<NetecoUserAgreement>``
        """
        target = "/rest/dp/organization/v5/statement/get/{type}"
        target = target.replace("{type}", quote(str(type), safe=""))
        return self._c.request("GET", target, params=None)

    def picture_code_pre_verify(self, *, body: Any = None) -> Any:
        """POST /rest/dp/organization/v5/picture-code/preVerify

        App: ``SaasLoginServiceApi.q`` → ``Observable<Boolean>``
        """
        target = "/rest/dp/organization/v5/picture-code/preVerify"
        return self._c.request("POST", target, params=None, json=body)

    def query_secure_policy(self) -> Any:
        """GET /rest/dp/organization/v5/user/value-policy

        App: ``SaasLoginServiceApi.querySecurePolicy`` → ``Observable<NetecoSecurePolicy>``
        """
        target = "/rest/dp/organization/v5/user/value-policy"
        return self._c.request("GET", target, params=None)

    def sign_type(self, type: str, *, body: Any = None) -> Any:
        """POST /rest/dp/organization/v5/statement/sign/{type}

        App: ``SaasLoginServiceApi.o`` → ``Observable<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/rest/dp/organization/v5/statement/sign/{type}"
        target = target.replace("{type}", quote(str(type), safe=""))
        return self._c.request("POST", target, params=None, json=body, raw=True)

    def statement_need_sign(self, *, user_name: Any = None) -> Any:
        """GET /rest/dp/organization/v5/statement/need-sign

        App: ``SaasLoginServiceApi.b`` → ``Observable<List<String>>``
        """
        target = "/rest/dp/organization/v5/statement/need-sign"
        query: list[tuple[str, Any]] = []
        _add(query, "userName", user_name)
        return self._c.request("GET", target, params=query or None)

    def user_change_value(self, *, body: Any = None) -> Any:
        """POST /rest/dp/organization/v5/user/change-value

        App: ``SaasLoginServiceApi.g`` → ``Observable<NetecoLoginResult>``
        """
        target = "/rest/dp/organization/v5/user/change-value"
        return self._c.request("POST", target, params=None, json=body)

    def user_check(self, *, body: Any = None) -> Any:
        """POST /rest/dp/organization/v5/user/check

        App: ``SaasLoginServiceApi.f`` → ``Observable<CheckUserContactResult>``
        """
        target = "/rest/dp/organization/v5/user/check"
        return self._c.request("POST", target, params=None, json=body)

    def user_check_identity(self, *, body: Any = None) -> Any:
        """POST /rest/dp/organization/v5/user/check-identity

        App: ``SaasLoginServiceApi.k`` → ``Observable<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/rest/dp/organization/v5/user/check-identity"
        return self._c.request("POST", target, params=None, json=body, raw=True)

    def user_check_value(self, *, body: Any = None) -> Any:
        """POST /rest/dp/organization/v5/user/check-value

        App: ``SaasLoginServiceApi.n`` → ``Observable<Boolean>``
        """
        target = "/rest/dp/organization/v5/user/check-value"
        return self._c.request("POST", target, params=None, json=body)

    def user_login(self, *, body: Any = None) -> Any:
        """POST /rest/dp/organization/v5/user/login

        App: ``SaasLoginServiceApi.a`` → ``Observable<NetecoLoginResult>``
        """
        target = "/rest/dp/organization/v5/user/login"
        return self._c.request("POST", target, params=None, json=body)

    def user_need_pic_code(self) -> Any:
        """GET /rest/dp/organization/v5/user/need-pic-code

        App: ``SaasLoginServiceApi.d`` → ``Observable<Boolean>``
        """
        target = "/rest/dp/organization/v5/user/need-pic-code"
        return self._c.request("GET", target, params=None)

    def user_register(self, *, body: Any = None) -> Any:
        """POST /rest/dp/organization/v5/user/register

        App: ``SaasLoginServiceApi.i`` → ``Observable<NetecoLoginResult>``
        """
        target = "/rest/dp/organization/v5/user/register"
        return self._c.request("POST", target, params=None, json=body)

    def user_register_enable(self) -> Any:
        """GET /rest/dp/organization/v5/user/register-enable

        App: ``SaasLoginServiceApi.e`` → ``Observable<Boolean>``
        """
        target = "/rest/dp/organization/v5/user/register-enable"
        return self._c.request("GET", target, params=None)

    def user_reset_value(self, *, body: Any = None) -> Any:
        """POST /rest/dp/organization/v5/user/reset-value

        App: ``SaasLoginServiceApi.l`` → ``Observable<Boolean>``
        """
        target = "/rest/dp/organization/v5/user/reset-value"
        return self._c.request("POST", target, params=None, json=body)

    def verification_code_check(self, *, body: Any = None) -> Any:
        """POST /rest/dp/organization/v5/verification-code/check

        App: ``SaasLoginServiceApi.p`` → ``Observable<Object>``
        """
        target = "/rest/dp/organization/v5/verification-code/check"
        return self._c.request("POST", target, params=None, json=body)

    def verification_code_picture(self, *, timestamp: Any = None) -> Any:
        """GET /rest/dp/organization/v5/verification-code/picture

        App: ``SaasLoginServiceApi.m`` → ``Observable<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/rest/dp/organization/v5/verification-code/picture"
        query: list[tuple[str, Any]] = []
        _add(query, "timestamp", timestamp)
        return self._c.request("GET", target, params=query or None, raw=True)

    def verification_code_type(self, type: str, *, body: Any = None) -> Any:
        """POST /rest/dp/organization/v5/verification-code/{type}

        App: ``SaasLoginServiceApi.j`` → ``Observable<Object>``
        """
        target = "/rest/dp/organization/v5/verification-code/{type}"
        target = target.replace("{type}", quote(str(type), safe=""))
        return self._c.request("POST", target, params=None, json=body)


class SignalEndpoints:
    """Endpoints of ``SignalServiceApi``."""

    def __init__(self, client: Client):
        self._c = client

    def action_fsu_vpn_config(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /action/FsuVPNConfig

        App: ``SignalServiceApi.e`` → ``Observable<String>``
        """
        target = "/action/FsuVPNConfig"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def action_recover_config(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /action/recoverConfig

        App: ``SignalServiceApi.x`` → ``Observable<String>``
        """
        target = "/action/recoverConfig"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def action_set_app_ip_info(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /action/setAppIpInfo

        App: ``SignalServiceApi.Q`` → ``Observable<String>``
        """
        target = "/action/setAppIpInfo"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def action_set_backp_ip_info(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /action/setBackpIpInfo

        App: ``SignalServiceApi.q`` → ``Observable<String>``
        """
        target = "/action/setBackpIpInfo"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def action_set_camera_ip_info(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /action/setCameraIpInfo

        App: ``SignalServiceApi.G`` → ``Observable<String>``
        """
        target = "/action/setCameraIpInfo"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def action_set_dry_contact_info(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None, form: dict[str, Any] | None = None) -> Any:
        """POST /action/setDryContactInfo

        App: ``SignalServiceApi.z`` → ``Observable<String>``
        """
        target = "/action/setDryContactInfo"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=query or None, data=data or None)

    def action_set_ip_info(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /action/setIpInfo

        App: ``SignalServiceApi.i`` → ``Observable<String>``
        """
        target = "/action/setIpInfo"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def action_set_nat_router_info(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /action/setNatRouterInfo

        App: ``SignalServiceApi.f`` → ``Observable<String>``
        """
        target = "/action/setNatRouterInfo"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def action_set_negotiate_enable_status(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None, form: dict[str, Any] | None = None) -> Any:
        """POST /action/setNegotiateEnableStatus

        App: ``SignalServiceApi.J`` → ``Observable<String>``
        """
        target = "/action/setNegotiateEnableStatus"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=query or None, data=data or None)

    def action_set_neteco_info(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /action/setNetecoInfo

        App: ``SignalServiceApi.s`` → ``Observable<String>``
        """
        target = "/action/setNetecoInfo"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def action_set_network_comm_mode_info(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /action/SetNetworkCommModeInfo

        App: ``SignalServiceApi.c`` → ``Observable<String>``
        """
        target = "/action/SetNetworkCommModeInfo"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def action_set_network_para(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /action/setNetworkPara

        App: ``SignalServiceApi.v`` → ``Observable<String>``
        """
        target = "/action/setNetworkPara"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def action_set_platform_param(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /action/setPlatformParam

        App: ``SignalServiceApi.w`` → ``Observable<String>``
        """
        target = "/action/setPlatformParam"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def action_set_re_challenge_info(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /action/SetReChallengeInfo

        App: ``SignalServiceApi.B`` → ``Observable<String>``
        """
        target = "/action/SetReChallengeInfo"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def action_set_serial_port_info(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None, form: dict[str, Any] | None = None) -> Any:
        """POST action/setSerialPortInfo

        App: ``SignalServiceApi.C`` → ``Observable<String>``
        """
        target = "action/setSerialPortInfo"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=query or None, data=data or None)

    def action_set_serial_port_mode(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None, form: dict[str, Any] | None = None) -> Any:
        """POST /action/setSerialPortMode

        App: ``SignalServiceApi.t`` → ``Observable<String>``
        """
        target = "/action/setSerialPortMode"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=query or None, data=data or None)

    def action_set_site_name(self, *, site_name: Any = None, form: dict[str, Any] | None = None) -> Any:
        """POST /action/setSiteName

        App: ``SignalServiceApi.d`` → ``Observable<db7<String>>``
        """
        target = "/action/setSiteName"
        data: dict[str, Any] = dict(form or {})
        if site_name is not None:
            data["siteName"] = site_name
        return self._c.request("POST", target, params=None, data=data or None)

    def action_set_vlan_info(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /action/setVlanInfo

        App: ``SignalServiceApi.p`` → ``Observable<String>``
        """
        target = "/action/setVlanInfo"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def action_setbrige_ip_info(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /action/setbrigeIpInfo

        App: ``SignalServiceApi.F`` → ``Observable<String>``
        """
        target = "/action/setbrigeIpInfo"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def config_drycontact_asp(self) -> Any:
        """GET /config_drycontact.asp

        App: ``SignalServiceApi.r`` → ``Observable<String>``
        """
        target = "/config_drycontact.asp"
        return self._c.request("GET", target, params=None)

    def config_neteco_asp(self) -> Any:
        """GET /config_neteco.asp

        App: ``SignalServiceApi.g`` → ``Observable<String>``
        """
        target = "/config_neteco.asp"
        return self._c.request("GET", target, params=None)

    def config_serialport_asp(self) -> Any:
        """GET /config_serialport.asp

        App: ``SignalServiceApi.j`` → ``Observable<String>``
        """
        target = "/config_serialport.asp"
        return self._c.request("GET", target, params=None)

    def config_system_ip_asp(self) -> Any:
        """GET /config_system_ip.asp

        App: ``SignalServiceApi.o`` → ``Observable<String>``
        """
        target = "/config_system_ip.asp"
        return self._c.request("GET", target, params=None)

    def d(self, url: str, *, form: dict[str, Any] | None = None) -> Any:
        """POST <url>

        App: ``SignalServiceApi.D`` → ``Observable<String>``
        """
        target = url
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def device_get_singal_values(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v2/commonbusiness/device/getSingalValues

        App: ``SignalServiceApi.a`` → ``Observable<BaseResponse<String>>``

        Body ``NetecoSignalParam``: ``deviceSingal``, ``fdn``, ``deviceDn``, ``deviceMocId``, ``singleIds``
        """
        target = "/rest/neteco/phoneapp/v2/commonbusiness/device/getSingalValues"
        return self._c.request("POST", target, params=None, json=body)

    def get_backup_info_ip_asp(self) -> Any:
        """GET get_backup_info_ip.asp

        App: ``SignalServiceApi.b`` → ``Observable<String>``
        """
        target = "get_backup_info_ip.asp"
        return self._c.request("GET", target, params=None)

    def get_bport_batchinfo_for_liveapp_asp(self) -> Any:
        """POST /get_bport_batchinfo_for_liveapp.asp

        App: ``SignalServiceApi.S`` → ``Observable<String>``
        """
        target = "/get_bport_batchinfo_for_liveapp.asp"
        return self._c.request("POST", target, params=None)

    def get_controller_type(self) -> Any:
        """GET /get_controller_type.asp

        App: ``SignalServiceApi.getControllerType`` → ``Observable<String>``
        """
        target = "/get_controller_type.asp"
        return self._c.request("GET", target, params=None)

    def get_gprs_info_asp(self) -> Any:
        """GET /get_gprs_info.asp

        App: ``SignalServiceApi.K`` → ``Observable<String>``
        """
        target = "/get_gprs_info.asp"
        return self._c.request("GET", target, params=None)

    def get_monitor_info_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_monitor_info.asp

        App: ``SignalServiceApi.R`` → ``Observable<String>``
        """
        target = "/get_monitor_info.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_neteco_info_asp(self) -> Any:
        """GET /get_neteco_info.asp

        App: ``SignalServiceApi.L`` → ``Observable<String>``
        """
        target = "/get_neteco_info.asp"
        return self._c.request("GET", target, params=None)

    def get_platform_param_asp(self, *, type: Any = None) -> Any:
        """GET /get_platform_param.asp

        App: ``SignalServiceApi.n`` → ``Observable<String>``
        """
        target = "/get_platform_param.asp"
        query: list[tuple[str, Any]] = []
        _add(query, "type", type)
        return self._c.request("GET", target, params=query or None)

    def get_recert_enable_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /get_recert_enable.asp

        App: ``SignalServiceApi.H`` → ``Observable<String>``
        """
        target = "/get_recert_enable.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def get_setup_para_info_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /get_setup_para_info.asp

        App: ``SignalServiceApi.A`` → ``Observable<String>``
        """
        target = "/get_setup_para_info.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def get_signal_value(self, *, type: Any = None, para1: Any = None, para2: Any = None, form: dict[str, Any] | None = None) -> Any:
        """POST /get_signal_value.asp

        App: ``SignalServiceApi.getSignalValue`` → ``Observable<String>``
        """
        target = "/get_signal_value.asp"
        data: dict[str, Any] = dict(form or {})
        if type is not None:
            data["type"] = type
        if para1 is not None:
            data["para1"] = para1
        if para2 is not None:
            data["para2"] = para2
        return self._c.request("POST", target, params=None, data=data or None)

    def get_site_info(self, *, type_id: Any = None, form: dict[str, Any] | None = None) -> Any:
        """POST /get_site_info.asp

        App: ``SignalServiceApi.getSiteInfo`` → ``Observable<String>``
        """
        target = "/get_site_info.asp"
        data: dict[str, Any] = dict(form or {})
        if type_id is not None:
            data["typeId"] = type_id
        return self._c.request("POST", target, params=None, data=data or None)

    def get_software_package_name_asp(self) -> Any:
        """POST /get_software_package_name.asp

        App: ``SignalServiceApi.P`` → ``Observable<String>``
        """
        target = "/get_software_package_name.asp"
        return self._c.request("POST", target, params=None)

    def get_suport_gprs_asp(self) -> Any:
        """GET /get_suport_gprs.asp

        App: ``SignalServiceApi.m`` → ``Observable<String>``
        """
        target = "/get_suport_gprs.asp"
        return self._c.request("GET", target, params=None)

    def get_sys_ip_and_dns_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /get_sys_ip_and_dns.asp

        App: ``SignalServiceApi.U`` → ``Observable<db7<String>>``
        """
        target = "/get_sys_ip_and_dns.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def get_sys_ip_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /get_sys_ip.asp

        App: ``SignalServiceApi.M`` → ``Observable<String>``
        """
        target = "/get_sys_ip.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def get_system_support_fe_asp(self) -> Any:
        """GET /get_system_support_FE.asp

        App: ``SignalServiceApi.N`` → ``Observable<String>``
        """
        target = "/get_system_support_FE.asp"
        return self._c.request("GET", target, params=None)

    def get_token(self) -> Any:
        """GET /get_csrf_info.asp

        App: ``SignalServiceApi.getToken`` → ``Observable<String>``
        """
        target = "/get_csrf_info.asp"
        return self._c.request("GET", target, params=None)

    def get_u32_signal_value_asp(self, *, type: Any = None, para1: Any = None, para2: Any = None, form: dict[str, Any] | None = None) -> Any:
        """POST /get_u32_signal_value.asp

        App: ``SignalServiceApi.E`` → ``Observable<String>``
        """
        target = "/get_u32_signal_value.asp"
        data: dict[str, Any] = dict(form or {})
        if type is not None:
            data["type"] = type
        if para1 is not None:
            data["para1"] = para1
        if para2 is not None:
            data["para2"] = para2
        return self._c.request("POST", target, params=None, data=data or None)

    def get_vlan_para_info_asp(self) -> Any:
        """POST /get_vlan_para_info.asp

        App: ``SignalServiceApi.T`` → ``Observable<String>``
        """
        target = "/get_vlan_para_info.asp"
        return self._c.request("POST", target, params=None)

    def get_wiring_config_info_asp(self) -> Any:
        """GET /get_wiring_config_info.asp

        App: ``SignalServiceApi.l`` → ``Observable<String>``
        """
        target = "/get_wiring_config_info.asp"
        return self._c.request("GET", target, params=None)

    def pdu_get_alarm_cfg_asp(self, *, type: Any = None, para: Any = None) -> Any:
        """GET /pdu_get_alarm_cfg.asp

        App: ``SignalServiceApi.h`` → ``Observable<String>``
        """
        target = "/pdu_get_alarm_cfg.asp"
        query: list[tuple[str, Any]] = []
        _add(query, "type", type)
        _add(query, "para", para)
        return self._c.request("GET", target, params=query or None)

    def set_bport_batchinfo_for_liveapp_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /set_bport_batchinfo_for_liveapp.asp

        App: ``SignalServiceApi.I`` → ``Observable<String>``
        """
        target = "/set_bport_batchinfo_for_liveapp.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def set_monitor_info_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /set_monitor_info.asp

        App: ``SignalServiceApi.O`` → ``Observable<String>``
        """
        target = "/set_monitor_info.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def set_monitor_info_asp_2(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /set_monitor_info.asp

        App: ``SignalServiceApi.a`` → ``Observable<String>``
        """
        target = "/set_monitor_info.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def set_monitor_info_asp_3(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /set_monitor_info.asp

        App: ``SignalServiceApi.k`` → ``Observable<String>``
        """
        target = "/set_monitor_info.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def set_wifi_comp_para_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /set_wifi_comp_para.asp

        App: ``SignalServiceApi.u`` → ``Observable<String>``
        """
        target = "/set_wifi_comp_para.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def set_wiring_config_info_asp(self, *, sigconfiglist: Any = None, form: dict[str, Any] | None = None) -> Any:
        """POST /set_wiring_config_info.asp

        App: ``SignalServiceApi.y`` → ``Observable<String>``
        """
        target = "/set_wiring_config_info.asp"
        data: dict[str, Any] = dict(form or {})
        if sigconfiglist is not None:
            data["sigconfiglist"] = sigconfiglist
        return self._c.request("POST", target, params=None, data=data or None)


class SiteEndpoints:
    """Endpoints of ``SiteServiceApi``."""

    def __init__(self, client: Client):
        self._c = client

    def cloud_service_device_detail(self, *, dn: Any = None) -> Any:
        """GET /rest/dp/dmaas/edgedc/v1/cloud-service/device-detail

        App: ``SiteServiceApi.b`` → ``Observable<BaseResponse<List<DomainNode>>>``
        """
        target = "/rest/dp/dmaas/edgedc/v1/cloud-service/device-detail"
        query: list[tuple[str, Any]] = []
        _add(query, "dn", dn)
        return self._c.request("GET", target, params=query or None)

    def device_get_manage_object(self, *, fdn: Any = None) -> Any:
        """GET /rest/neteco/phoneapp/v2/commonbusiness/device/getManageObject

        App: ``SiteServiceApi.a`` → ``Observable<BaseResponse<String>>``
        """
        target = "/rest/neteco/phoneapp/v2/commonbusiness/device/getManageObject"
        query: list[tuple[str, Any]] = []
        _add(query, "fdn", fdn)
        return self._c.request("GET", target, params=query or None)

    def type_get_basic_motype(self) -> Any:
        """GET /rest/neteco/config/type/v1/get-basic-motype

        App: ``SiteServiceApi.c`` → ``Observable<BaseResponse<NetEcoDomainTypeInfoResult>>``
        """
        target = "/rest/neteco/config/type/v1/get-basic-motype"
        return self._c.request("GET", target, params=None)


class UserEndpoints:
    """Endpoints of ``UserServiceApi``."""

    def __init__(self, client: Client):
        self._c = client

    def action_login(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /action/login

        App: ``UserServiceApi.a`` → ``Observable<String>``
        """
        target = "/action/login"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def action_logout(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /action/logout

        App: ``UserServiceApi.b`` → ``Observable<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/action/logout"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None, raw=True)

    def app_initializepassword(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/appauthen/v1/smapp/app/initializepassword

        App: ``UserServiceApi.o`` → ``Observable<BaseResponse<NetecoModifyPwdResult>>``
        """
        target = "/rest/neteco/appauthen/v1/smapp/app/initializepassword"
        return self._c.request("POST", target, params=None, json=body)

    def app_token(self, *, body: Any = None) -> Any:
        """DELETE /rest/neteco/appauthen/v1/smapp/app/token

        App: ``UserServiceApi.b`` → ``Observable<BaseResponse<Object>>``
        """
        target = "/rest/neteco/appauthen/v1/smapp/app/token"
        return self._c.request("DELETE", target, params=None, json=body)

    def app_token_2(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/appauthen/v1/smapp/app/token

        App: ``UserServiceApi.i`` → ``Observable<BaseResponse<NetecoLoginResult>>``

        Body ``NetecoUserParam``: ``appClientId``, ``grantType``, ``orgName``, ``refreshToken``, ``userName``, ``value``, ``verifyCode``
        """
        target = "/rest/neteco/appauthen/v1/smapp/app/token"
        return self._c.request("POST", target, params=None, json=body)

    def app_twofactorauthentication(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/appauthen/v1/smapp/app/twofactorauthentication

        App: ``UserServiceApi.s`` → ``Observable<BaseResponse<NetecoTwoFactorAuthResult>>``

        Body ``VerifyCodeParam``: ``appClientId``, ``deviceId``, ``newValue``, ``userName``, ``value``
        """
        target = "/rest/neteco/appauthen/v1/smapp/app/twofactorauthentication"
        return self._c.request("POST", target, params=None, json=body)

    def app_verifycode(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/appauthen/v1/smapp/app/verifycode

        App: ``UserServiceApi.a`` → ``Observable<BaseResponse<String>>``

        Body ``VerifyCodeParam``: ``appClientId``, ``deviceId``, ``newValue``, ``userName``, ``value``
        """
        target = "/rest/neteco/appauthen/v1/smapp/app/verifycode"
        return self._c.request("POST", target, params=None, json=body)

    def auth_cancel_authorization(self, *, body: Any = None) -> Any:
        """PUT /rest/dp/uidm/auth/v4/cancel-authorization

        App: ``UserServiceApi.l`` → ``Observable<BaseResponse<Object>>``
        """
        target = "/rest/dp/uidm/auth/v4/cancel-authorization"
        return self._c.request("PUT", target, params=None, json=body)

    def auth_session(self) -> Any:
        """GET /unisess/v1/auth/session

        App: ``UserServiceApi.d`` → ``Observable<NetEcoUserSessionInfoBean>``
        """
        target = "/unisess/v1/auth/session"
        return self._c.request("GET", target, params=None)

    def authenticate_checkuserpassword(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v1/authenticate/v1/checkuserpassword

        App: ``UserServiceApi.q`` → ``Observable<BaseResponse<String>>``
        """
        target = "/rest/neteco/phoneapp/v1/authenticate/v1/checkuserpassword"
        return self._c.request("POST", target, params=None, json=body)

    def authenticate_get_user_role(self) -> Any:
        """GET /rest/neteco/phoneapp/v1/authenticate/get-user-role

        App: ``UserServiceApi.m`` → ``Observable<BaseResponse<List<String>>>``
        """
        target = "/rest/neteco/phoneapp/v1/authenticate/get-user-role"
        return self._c.request("GET", target, params=None)

    def authenticate_modifyuserpassword(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/phoneapp/v1/authenticate/v1/modifyuserpassword

        App: ``UserServiceApi.k`` → ``Observable<BaseResponse<NetecoModifyPwdResult>>``
        """
        target = "/rest/neteco/phoneapp/v1/authenticate/v1/modifyuserpassword"
        return self._c.request("POST", target, params=None, json=body)

    def authorization_scenario(self, scenario: str) -> Any:
        """GET /rest/dpcloud/privacy/v1/authorization/{scenario}

        App: ``UserServiceApi.v`` → ``Observable<BaseResponse<PrivateStatusBean>>``
        """
        target = "/rest/dpcloud/privacy/v1/authorization/{scenario}"
        target = target.replace("{scenario}", quote(str(scenario), safe=""))
        return self._c.request("GET", target, params=None)

    def authorization_scenario_2(self, scenario: str) -> Any:
        """POST /rest/dpcloud/privacy/v1/authorization/{scenario}

        App: ``UserServiceApi.n`` → ``Observable<BaseResponse<Object>>``
        """
        target = "/rest/dpcloud/privacy/v1/authorization/{scenario}"
        target = target.replace("{scenario}", quote(str(scenario), safe=""))
        return self._c.request("POST", target, params=None)

    def change_default_pwd_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /change_default_pwd.asp

        App: ``UserServiceApi.l`` → ``Observable<String>``
        """
        target = "/change_default_pwd.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def charge_register(self, *, body: Any = None) -> Any:
        """POST /rest/neteco/appauthen/charge/register

        App: ``UserServiceApi.c`` → ``Observable<BaseResponse<OauthBean>>``

        Body ``RegisterParam``: ``appClientId``, ``contactType``, ``email``, ``nationCode``, ``phone``, ``value``, ``userName``, ``verificationCode``
        """
        target = "/rest/neteco/appauthen/charge/register"
        return self._c.request("POST", target, params=None, json=body)

    def clauses_releases(self, *, app_id: Any = None, is_guest: Any = None, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/dpcloud/privacy/v1/clauses/releases

        App: ``UserServiceApi.g`` → ``Observable<List<ClauseBean>>``
        """
        target = "/rest/dpcloud/privacy/v1/clauses/releases"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        hdrs: dict[str, str] = {}
        if app_id is not None:
            hdrs["app-id"] = str(app_id)
        if is_guest is not None:
            hdrs["is-guest"] = str(is_guest)
        return self._c.request("GET", target, params=query or None, headers=hdrs or None)

    def common_commoner_router_query_features(self) -> Any:
        """GET /rest/neteco/phoneapp/v2/common/commoner?router=query-features

        App: ``UserServiceApi.j`` → ``Observable<BaseResponse<List<NetEcoSupportFeatureBean>>>``
        """
        target = "/rest/neteco/phoneapp/v2/common/commoner?router=query-features"
        return self._c.request("GET", target, params=None)

    def company_sendemail(self, *, body: Any = None) -> Any:
        """POST /rest/netecophoneappservice/powermate/company/v1/sendemail

        App: ``UserServiceApi.w`` → ``Observable<InstallerRegisterResponse>``
        """
        target = "/rest/netecophoneappservice/powermate/company/v1/sendemail"
        return self._c.request("POST", target, params=None, json=body)

    def datacenter_getuserdetailinfo(self) -> Any:
        """GET /rest/neteco/phoneapp/v1/datacenter/getuserdetailinfo

        App: ``UserServiceApi.e`` → ``Observable<UserInfo>``
        """
        target = "/rest/neteco/phoneapp/v1/datacenter/getuserdetailinfo"
        return self._c.request("GET", target, params=None)

    def datacenter_roleopers(self) -> Any:
        """GET /rest/neteco/phoneapp/v1/datacenter/roleopers

        App: ``UserServiceApi.h`` → ``Observable<UserRolePermissionBean>``
        """
        target = "/rest/neteco/phoneapp/v1/datacenter/roleopers"
        return self._c.request("GET", target, params=None)

    def get_csrf_info_asp(self) -> Any:
        """GET /get_csrf_info.asp

        App: ``UserServiceApi.j`` → ``Observable<String>``
        """
        target = "/get_csrf_info.asp"
        return self._c.request("GET", target, params=None)

    def get_modify_pwd_user_list_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /get_modify_pwd_user_list.asp

        App: ``UserServiceApi.q`` → ``Observable<String>``
        """
        target = "/get_modify_pwd_user_list.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def get_user_priv_asp(self) -> Any:
        """GET /get_user_priv.asp

        App: ``UserServiceApi.d`` → ``Observable<String>``
        """
        target = "/get_user_priv.asp"
        return self._c.request("GET", target, params=None)

    def get_verify_code_asp(self, *, operatetype: Any = None) -> Any:
        """GET /get_verify_code.asp

        App: ``UserServiceApi.g`` → ``Observable<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/get_verify_code.asp"
        query: list[tuple[str, Any]] = []
        _add(query, "operatetype", operatetype)
        return self._c.request("GET", target, params=query or None, raw=True)

    def get_verify_display_state_asp(self, *, operatetype: Any = None) -> Any:
        """GET /get_verify_display_state.asp

        App: ``UserServiceApi.f`` → ``Observable<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/get_verify_display_state.asp"
        query: list[tuple[str, Any]] = []
        _add(query, "operatetype", operatetype)
        return self._c.request("GET", target, params=query or None, raw=True)

    def get_verify_display_state_asp_operatetype(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /get_verify_display_state.asp?operatetype=

        App: ``UserServiceApi.p`` → ``Observable<db7<String>>``
        """
        target = "/get_verify_display_state.asp?operatetype="
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def get_wifi_comp_para_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /get_wifi_comp_para.asp

        App: ``UserServiceApi.m`` → ``Observable<String>``
        """
        target = "/get_wifi_comp_para.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def privacy_policy_scenario(self, scenario: str, *, language: Any = None) -> Any:
        """GET /rest/dpcloud/privacy/v1/privacy-policy/{scenario}

        App: ``UserServiceApi.t`` → ``Observable<BaseResponse<AgreementBean>>``
        """
        target = "/rest/dpcloud/privacy/v1/privacy-policy/{scenario}"
        target = target.replace("{scenario}", quote(str(scenario), safe=""))
        query: list[tuple[str, Any]] = []
        _add(query, "language", language)
        return self._c.request("GET", target, params=query or None)

    def proc_unauthorized_request_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """POST /proc_unauthorized_request.asp

        App: ``UserServiceApi.e`` → ``Observable<String>``
        """
        target = "/proc_unauthorized_request.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("POST", target, params=query or None)

    def query_secure_policy(self) -> Any:
        """GET /rest/netecophoneappservice/powermate/security/v1/policy

        App: ``UserServiceApi.querySecurePolicy`` → ``Observable<NetecoSecurePolicy>``
        """
        target = "/rest/netecophoneappservice/powermate/security/v1/policy"
        return self._c.request("GET", target, params=None)

    def request_user_state_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /request_user_state.asp

        App: ``UserServiceApi.h`` → ``Observable<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/request_user_state.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None, raw=True)

    def request_user_state_asp_2(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /request_user_state.asp

        App: ``UserServiceApi.o`` → ``Observable<BaseResponse<String>>``
        """
        target = "/request_user_state.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def reset_pwd(self, *, body: Any = None) -> Any:
        """PUT /rest/netecophoneappservice/powermate/security/v1/value

        App: ``UserServiceApi.resetPwd`` → ``Observable<BaseResponse<NetecoResetPwdResult>>``
        """
        target = "/rest/netecophoneappservice/powermate/security/v1/value"
        return self._c.request("PUT", target, params=None, json=body)

    def security_picture_verify_code(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /rest/netecophoneappservice/powermate/security/v1/pictureVerifyCode

        App: ``UserServiceApi.u`` → ``Observable<NetecoVerifyCodeInfo>``
        """
        target = "/rest/netecophoneappservice/powermate/security/v1/pictureVerifyCode"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def security_usercontact(self, *, body: Any = None) -> Any:
        """POST /rest/netecophoneappservice/powermate/security/v1/usercontact

        App: ``UserServiceApi.f`` → ``Observable<BaseResponse<CheckExistResultBean>>``
        """
        target = "/rest/netecophoneappservice/powermate/security/v1/usercontact"
        return self._c.request("POST", target, params=None, json=body)

    def security_verification_code(self, *, body: Any = None) -> Any:
        """POST /rest/netecophoneappservice/powermate/security/v1/verification_code

        App: ``UserServiceApi.r`` → ``Observable<BaseResponse<SendValidEmailCodeBean>>``
        """
        target = "/rest/netecophoneappservice/powermate/security/v1/verification_code"
        return self._c.request("POST", target, params=None, json=body)

    def set_default_users_pwd_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /set_default_users_pwd.asp

        App: ``UserServiceApi.n`` → ``Observable<String>``
        """
        target = "/set_default_users_pwd.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def set_recert_asp(self, *, params: dict[str, Any] | list[tuple[str, Any]] | None = None) -> Any:
        """GET /set_recert.asp

        App: ``UserServiceApi.r`` → ``Observable<String>``
        """
        target = "/set_recert.asp"
        query: list[tuple[str, Any]] = []
        _extend(query, params)
        return self._c.request("GET", target, params=query or None)

    def set_recert_asp_2(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /set_recert.asp

        App: ``UserServiceApi.s`` → ``Observable<String>``
        """
        target = "/set_recert.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def set_user_info_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /set_user_info.asp

        App: ``UserServiceApi.k`` → ``Observable<String>``
        """
        target = "/set_user_info.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def set_wifi_comp_para_asp(self, *, form: dict[str, Any] | None = None) -> Any:
        """POST /set_wifi_comp_para.asp

        App: ``UserServiceApi.c`` → ``Observable<String>``
        """
        target = "/set_wifi_comp_para.asp"
        data: dict[str, Any] = dict(form or {})
        return self._c.request("POST", target, params=None, data=data or None)

    def userext_company_lookup(self, *, user_id: Any = None) -> Any:
        """GET /rest/neteco/phoneapp/powermate/organization/v2/userext/company-lookup

        App: ``UserServiceApi.p`` → ``Observable<BaseResponse<Object>>``
        """
        target = "/rest/neteco/phoneapp/powermate/organization/v2/userext/company-lookup"
        query: list[tuple[str, Any]] = []
        _add(query, "userId", user_id)
        return self._c.request("GET", target, params=query or None)

    def valid_image_code(self, *, body: Any = None) -> Any:
        """POST /rest/netecophoneappservice/powermate/security/v1/prevalidverifycode

        App: ``UserServiceApi.validImageCode`` → ``Observable<BaseResponse<Boolean>>``
        """
        target = "/rest/netecophoneappservice/powermate/security/v1/prevalidverifycode"
        return self._c.request("POST", target, params=None, json=body)

    def vercode_path(self, path: str) -> Any:
        """GET /images/vercode/{path}

        App: ``UserServiceApi.i`` → ``Observable<ResponseBody>``

        Returns the raw :class:`requests.Response`.
        """
        target = "/images/vercode/{path}"
        target = target.replace("{path}", quote(str(path), safe=""))
        return self._c.request("GET", target, params=None, raw=True)


class Endpoints:
    """All endpoints of the app, grouped."""

    def __init__(self, client: Client):
        self.alarm = AlarmEndpoints(client)
        self.alarm_service_patch = AlarmServicePatchEndpoints(client)
        self.app = AppEndpoints(client)
        self.charger = ChargerEndpoints(client)
        self.charger_station = ChargerStationEndpoints(client)
        self.config = ConfigEndpoints(client)
        self.device = DeviceEndpoints(client)
        self.download_apk = DownloadApkEndpoints(client)
        self.dp_cloud_user = DpCloudUserEndpoints(client)
        self.fcom_alarm = FcomAlarmEndpoints(client)
        self.file_manager = FileManagerEndpoints(client)
        self.function_request = FunctionRequestEndpoints(client)
        self.general = GeneralEndpoints(client)
        self.i_package = IPackageEndpoints(client)
        self.monitor = MonitorEndpoints(client)
        self.platform = PlatformEndpoints(client)
        self.saas_login = SaasLoginEndpoints(client)
        self.signal = SignalEndpoints(client)
        self.site = SiteEndpoints(client)
        self.user = UserEndpoints(client)


#: (group, method, http method, path) of every generated endpoint
ENDPOINTS: list[tuple[str, str, str, str | None]] = [
    ('alarm', 'alarm_alarm_count', 'POST', '/rest/dp/dmaas/edgedc/v1/alarm/alarm-count'),
    ('alarm', 'alarm_alarm_detail', 'GET', '/rest/dp/dmaas/edgedc/v1/alarm/alarm-detail'),
    ('alarm', 'alarm_alarm_list', 'POST', '/rest/dp/dmaas/edgedc/v1/alarm/alarm-list'),
    ('alarm', 'alarm_alarm_reasons', 'GET', '/rest/neteco/modelmgr/v1/alarm/alarm-reasons'),
    ('alarm', 'alarm_get_alarm_count', 'POST', '/rest/neteco/phoneapp/v2/alarm/getAlarmCount'),
    ('alarm', 'alarm_get_alarm_detail', 'GET', 'rest/neteco/phoneapp/v2/alarm/getAlarmDetail'),
    ('alarm', 'alarm_get_alarm_list', 'POST', '/rest/neteco/phoneapp/v2/alarm/getAlarmList'),
    ('alarm', 'alarm_history_alarm_list', 'POST', '/rest/dp/dmaas/edgedc/v1/alarm/history-alarm-list'),
    ('alarm', 'common_commoner', 'GET', '/rest/neteco/phoneapp/v2/common/commoner'),
    ('alarm', 'get_alarm_cfg_asp', 'POST', '/get_alarm_cfg.asp'),
    ('alarm', 'get_history_info_asp', 'GET', '/get_history_info.asp'),
    ('alarm', 'get_monitor_info_asp', 'GET', '/get_monitor_info.asp'),
    ('alarm', 'global_alarm_operation_progress', 'GET', 'rest/neteco/phoneapp/v1/global/alarmOperationProgress'),
    ('alarm', 'global_set_current_alarm_status', 'GET', '/rest/neteco/phoneapp/v1/global/set-current-alarm-status'),
    ('alarm', 'set_alarm_cfg_asp', 'POST', '/set_alarm_cfg.asp'),
    ('alarm', 'set_monitor_info_asp', 'POST', '/set_monitor_info.asp'),
    ('alarm_service_patch', 'alarm_app_alarm_details', 'GET', '/rest/neteco/phoneapp/v1/global/alarm/app-alarm-details'),
    ('alarm_service_patch', 'alarm_app_alarm_list', 'POST', '/rest/neteco/phoneapp/v1/global/alarm/app-alarm-list'),
    ('alarm_service_patch', 'datacenter_query_alarm_detail', 'GET', '/rest/neteco/phoneapp/v1/datacenter/query-alarm-detail'),
    ('alarm_service_patch', 'datacenter_query_alarm_list', 'POST', '/rest/neteco/phoneapp/v1/datacenter/query-alarm-list'),
    ('app', 'abort_use_item', 'POST', '/rest/pvms/web/privacy/v1/privacy/disagree'),
    ('app', 'add_physics_view_page', 'POST', '/rest/pvms/web/station/v1/layout/sheet/add-sheet'),
    ('app', 'add_station_roof', 'POST', '/rest/dp/pvms/station/v1/layout/buildings'),
    ('app', 'alarm_new_clear', 'POST', '/rest/pvms/fm/v1/operation-job'),
    ('app', 'apply_admin_status', 'GET', '/rest/dp/pvms/organization/v1/approval/role-change/apply-status'),
    ('app', 'apply_count', 'POST', '/rest/pvms/web/company/v1/selfregister/installer/apply'),
    ('app', 'auth_phone_or_email', 'POST', '/rest/neteco/phoneapp/v1/authenticate/v1/getphoneverificationcode'),
    ('app', 'bind_device_to_user', 'POST', '/rest/neteco/web/imodbus/v1/opening-operation/bind-users'),
    ('app', 'bind_solar_account', 'POST', '/rest/dp/pvms/netecoorganizationservice/v1/users/uniportal-bind'),
    ('app', 'cancel_plant_authorized', 'PUT', '/rest/dp/pvms/organization-website/v1/apply2authorization/cancel-task'),
    ('app', 'change_privilege', 'PUT', '/rest/dp/pvms/web/nbi/v2/application-privilege'),
    ('app', 'change_pwd', 'POST', '/rest/neteco/appauthen/v1/smapp/app/initializepassword'),
    ('app', 'charging_gun_status', 'GET', '/rest/pvms/web/station/v1/overview/charging-gun-status'),
    ('app', 'check_code_two_verify_step', 'PUT', '/rest/dp/uidm/users/v1/user/accountcenter?updateType=twoFactorAuthenticationStatus&instanceId=smartpvms'),
    ('app', 'check_config_pass_word', 'POST', 'rest/pvms/web/management/v1/config/change_Pwd'),
    ('app', 'check_duplication', 'POST', '/rest/neteco/web/organization/v2/userext/contact-duplication-check'),
    ('app', 'check_email_is_exist', 'POST', '/rest/pvms/web/security/v1/usercontact'),
    ('app', 'check_email_name_consistency', 'POST', '/rest/dp/pvms/netecoorganizationservice/v2/username-consistency'),
    ('app', 'check_invite_contact', 'POST', '/rest/neteco/web/organization/v2/users/check-contact-to-invite'),
    ('app', 'check_migrate_plant', 'POST', '/rest/dp/pvms/netecoorganizationservice/v2/migrate/owner/check'),
    ('app', 'check_pass_word', 'POST', '/rest/neteco/phoneapp/v1/authenticate/v1/checkuserpassword'),
    ('app', 'check_pwd_weak', 'PUT', '/rest/pvms/web/security/v1/checkpwdweak'),
    ('app', 'check_share_station', 'GET', '/rest/pvms/web/sharestation/v1/check-share-station'),
    ('app', 'check_station_contact_valid', 'POST', '/rest/neteco/web/config/domain/v3/power-station/check-contactinfo'),
    ('app', 'check_station_name', 'GET', '/rest/neteco/web/config/domain/v1/power-station/check-name'),
    ('app', 'check_station_permission', 'POST', '/rest/pvms/web/{path}/v1/processauthority'),
    ('app', 'check_user_in_saas', 'GET', '/rest/dp/pvms/organization/v1/user/check/saas-status'),
    ('app', 'check_user_is_repeat', 'GET', '/rest/neteco/web/organization/v2/userext/name-duplication-check'),
    ('app', 'check_verify_code', 'POST', '/rest/dp/uidm/auth/v2/check-verify-code'),
    ('app', 'clear_or_sure_alarm', 'GET', '/rest/neteco/phoneapp/v1/global/set-current-alarm-status'),
    ('app', 'commit_new_alarm_defect', 'POST', '/rest/pvms/web/defect/v1'),
    ('app', 'company_lookup', 'GET', '/rest/neteco/web/organization/v2/userext/company-lookup'),
    ('app', 'complete_inspection_task', 'POST', '/rest/pvms/web/inspect/v1/complete'),
    ('app', 'config_plan', 'POST', '/rest/neteco/web/homemgr/v1/charger/plan/config-plan'),
    ('app', 'confirm_afc_alarm', 'GET', '/rest/pvms/web/alarm/v1/clear/afci'),
    ('app', 'create_credential', 'POST', '/rest/dp/pvms/web/nbi/v2/application-credential'),
    ('app', 'create_defect_task', 'POST', '/rest/pvms/web/defect/v1'),
    ('app', 'create_defect_update_task', 'POST', '/rest/neteco/web/imodbus/v1/upgrade-management/defect-upgrade-confirm'),
    ('app', 'create_dn_tariff', 'POST', '/rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/tariff'),
    ('app', 'create_inspection_task', 'POST', '/rest/pvms/web/inspect/v1/task'),
    ('app', 'create_live_data_subscribe', 'POST', '/rest/dp/pvms/livedata/v1/subscribe'),
    ('app', 'create_migrate_task', 'POST', '/rest/dp/pvms/netecoorganizationservice/v2/migrate/owner/plant-task'),
    ('app', 'create_role_change', 'POST', '/rest/dp/pvms/organization/v1/approval/role-change/application'),
    ('app', 'create_station', 'POST', '/rest/neteco/web/config/domain/v1/power-station/create-bound-plant'),
    ('app', 'create_station_v2', 'POST', '/rest/neteco/web/config/domain/v2/power-station/create-bound-plant'),
    ('app', 'create_station_v3', 'POST', '/rest/neteco/web/config/domain/v3/power-station/create-bound-plant'),
    ('app', 'create_user', 'POST', '/rest/neteco/web/organization/v2/users'),
    ('app', 'deal_plant_approval', 'POST', '/rest/neteco/web/organization/v2/migrate/plant-task/approval'),
    ('app', 'deal_plant_authorized', 'PUT', '/rest/dp/pvms/organization-website/v1/apply2authorization/authorize-task'),
    ('app', 'del_devices', 'POST', '/rest/pvms/web/device/v1/delete-device'),
    ('app', 'delete_batch_list', 'POST', '/rest/neteco/web/imodbus/v1/ne-service/ne/batch-deletion'),
    ('app', 'delete_credential', 'DELETE', '/rest/dp/pvms/web/nbi/v2/application-credential'),
    ('app', 'delete_file', 'POST', '/rest/pvms/web/defect/v1/deleteFile'),
    ('app', 'delete_layout_sheet', 'DELETE', '/rest/pvms/web/station/v1/layout/sheet/delete-sheet'),
    ('app', 'delete_registration', 'POST', '/rest/neteco/web/organization/v2/users/deregistration'),
    ('app', 'delete_station_diagram', 'DELETE', '/rest/pvms/web/station/v1/diagram'),
    ('app', 'delete_station_diagrams', 'DELETE', '/rest/pvms/web/station/v1/diagram/delete-diagrams'),
    ('app', 'delete_station_roof', 'DELETE', '/rest/dp/pvms/station/v1/layout/buildings'),
    ('app', 'detect_disconnect', 'GET', '/rest/pvms/web/station/v1/layout/disconnect-detect-menu'),
    ('app', 'device_opt_compare', 'POST', '/rest/neteco/web/displacement/v1/device-compare'),
    ('app', 'device_replace', 'POST', '/rest/neteco/web/displacement/v1/device-replace'),
    ('app', 'device_update_confirm', 'POST', '/rest/neteco/web/imodbus/v1/upgrade-management/confirm'),
    ('app', 'device_upgrade_statistic', 'POST', '/rest/dp/iotdm/lifecycle/v1/operation/log'),
    ('app', 'disconnect_detect', 'POST', '/rest/pvms/web/station/v1/layout/inv-disconnect-detect'),
    ('app', 'disconnect_detect_progress', 'POST', '/rest/pvms/web/station/v1/layout/inv-disconnect-detect-progress'),
    ('app', 'disconnect_detect_result', 'POST', '/rest/pvms/web/station/v1/layout/disconnect-detect-result'),
    ('app', 'disconnect_list', 'GET', '/rest/pvms/web/station/v1/layout/can-disconnect-detect-invs'),
    ('app', 'do_complete_single_inspect', 'POST', '/rest/pvms/web/inspect/v1/complete'),
    ('app', 'do_request_item', 'GET', '/rest/pvms/web/inspect/v1/items/list'),
    ('app', 'down_load_file', 'GET', '/rest/pvms/web/defect/v1/downloadFile'),
    ('app', 'down_load_param_setting_file', 'POST', '/rest/dp/pvms/device/v1/device-export/export-config-signals'),
    ('app', 'download_file_get', 'GET', None),
    ('app', 'download_file_post', 'POST', None),
    ('app', 'download_upgrade_package', 'POST', '/rest/dp/iotdm/lifecycle/v1/swm/houp/download'),
    ('app', 'enable_user_status', 'PUT', '/rest/neteco/web/organization/v2/users/{user-id}/status'),
    ('app', 'get', 'GET', None),
    ('app', 'get_air_condition_data', 'GET', '/rest/pvms/web/business/v1/airconditioning/airconditioning-real-time'),
    ('app', 'get_air_condition_info', 'GET', '/rest/pvms/web/business/v1/airconditioning/airconditioning-basicinfo'),
    ('app', 'get_alarm_reasons', 'POST', '/rest/pvms/fm/v1/query/csns'),
    ('app', 'get_alarm_summary', 'POST', '/rest/neteco/phoneapp/v1/global/fusion_alarm_number'),
    ('app', 'get_app_user_task', 'GET', '/rest/pvms/web/appuser/v1/usertask'),
    ('app', 'get_apply_admin_detail', 'GET', '/rest/dp/pvms/organization/v1/approval/role-change/detail'),
    ('app', 'get_approval', 'POST', '/rest/neteco/web/organization/v2/migrate/plant-task/approval/query'),
    ('app', 'get_approval_detail', 'GET', '/rest/neteco/web/organization/v2/migrate/plant-task/approval/{taskId}/detail'),
    ('app', 'get_approver_list', 'GET', '/rest/dp/pvms/organization/v1/approval/role-change/approver-list'),
    ('app', 'get_auth_info_detail', 'GET', '/rest/dp/pvms/web/nbi/v1/north-app/auth/oauth2/auth-info'),
    ('app', 'get_auth_info_list', 'GET', '/rest/dp/pvms/web/nbi/v1/north-app/auth/oauth2/auth-info'),
    ('app', 'get_available_station_list', 'GET', '/rest/dp/pvms/dpoperation/v1/ess-promotion/analysis/available-station-list'),
    ('app', 'get_battery_cluster_data', 'GET', '/rest/neteco/bms/v1/energy-storage/battery-cluster-data'),
    ('app', 'get_change_device_energy', 'POST', '/rest/pvms/web/station/v1/layout/device-energy'),
    ('app', 'get_charge_config_info', 'POST', '/rest/neteco/web/homemgr/v1/device/get-config-info'),
    ('app', 'get_charge_feature', 'POST', '/rest/dp/web/homemgr/v1/charger/device/chargepile-features'),
    ('app', 'get_charge_realtime_info', 'POST', '/rest/neteco/web/homemgr/v1/device/get-realtime-info'),
    ('app', 'get_charge_status', 'POST', '/rest/neteco/web/homemgr/v1/charger/status/charge-status'),
    ('app', 'get_charge_update_list', 'GET', '/rest/neteco/web/homemgr/v1/upgrade/query-user-tasks'),
    ('app', 'get_city_list', 'GET', '/rest/dp/pvms/dporganizationwebsite/v3/company/province-city-list'),
    ('app', 'get_clauses_releases', 'GET', '/rest/dpcloud/privacy/v1/clauses/releases'),
    ('app', 'get_community_certification_info', 'GET', '/rest/dp/pvms/netecoorganizationservice/v1/company/community-certification-info'),
    ('app', 'get_company_bind_country_list', 'POST', '/rest/dp/pvms/pvmswebservice/v1/featureonline/no-login/switch-status'),
    ('app', 'get_company_bind_status', 'GET', '/rest/dp/organization/v2/company/bind-status'),
    ('app', 'get_company_bind_switch', 'GET', '/rest/dp/organization/v2/company/switch'),
    ('app', 'get_config_center_user_manual', 'GET', None),
    ('app', 'get_config_center_user_manual_2', 'GET', '/rest/dp/pvms/pvmswebservice/v1/configcenter/user-manual?configKey=app'),
    ('app', 'get_config_center_user_manual_timestamp', 'GET', None),
    ('app', 'get_config_center_user_manual_timestamp_2', 'GET', '/pvmsextwebsite/helpdocs/app/matedata.json'),
    ('app', 'get_config_signal', 'GET', '/rest/pvms/web/device/v1/deviceExt/get-config-signals'),
    ('app', 'get_config_signal_2', 'GET', '/rest/pvms/web/device/v1/deviceExt/get-config-signals'),
    ('app', 'get_container_info', 'GET', '/rest/pvms/web/business/v1/container/detail-basic'),
    ('app', 'get_credential', 'GET', '/rest/dp/pvms/web/nbi/v2/application-credential'),
    ('app', 'get_custom_operation_msg', 'GET', '/rest/dp/pvms/dpoperation/message/v1/operation-msg/validmsg'),
    ('app', 'get_custom_operation_msg_by_id', 'GET', '/rest/dp/pvms/dpoperation/message/v1/operation-msg/validmsg'),
    ('app', 'get_data', 'GET', None),
    ('app', 'get_dc_info', 'GET', '/rest/pvms/web/business/v1/dctodc/dctodc-realtime'),
    ('app', 'get_declare_read_status', 'GET', '/rest/dp/pvms/privacy/v1/sign/agree-status'),
    ('app', 'get_deployment_site', 'GET', '/rest/dp/pvms/pvmswebsite/v1/deployment'),
    ('app', 'get_device_info', 'POST', '/rest/neteco/web/config/device/v2/device-status-query'),
    ('app', 'get_device_information', 'GET', '/rest/pvms/web/business/v1/container/right-information'),
    ('app', 'get_device_realtime_info', 'POST', '/rest/neteco/monitor/v1/signal/common/sampling-signal'),
    ('app', 'get_device_show_enable', 'GET', '/rest/dp/pvms/web/v1/cm-switch'),
    ('app', 'get_device_signals', 'GET', '/rest/pvms/web/device/v1/deviceExt/get-device-signals'),
    ('app', 'get_device_signals_new', 'GET', '/rest/pvms/web/device/v1/deviceExt/get-device-signals'),
    ('app', 'get_device_statistics_signal', 'POST', '/rest/neteco/web/homemgr/v1/device/history/device-statistics-signal'),
    ('app', 'get_device_upgrade', 'GET', '/rest/neteco/web/imodbus/v1/upgrade-management/notes'),
    ('app', 'get_device_verify_code', 'GET', '/rest/dp/pvms/device/v1/verifycode'),
    ('app', 'get_dg_cost_status', 'GET', '/rest/dp/pvms/web/station/v1/dg-power-cost'),
    ('app', 'get_dn_buy_tariffs', 'GET', '/rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/tariffs'),
    ('app', 'get_dpa_user_status', 'GET', '/rest/dp/pvms/pvmsextwebservice/v1/dpa/manage/user-status'),
    ('app', 'get_effective_tariffs', 'GET', '/rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/effective-tariff'),
    ('app', 'get_emma_device_detail', 'GET', '/rest/dp/pvms/device/v1/load/hems-device-detail'),
    ('app', 'get_emma_re_model_support_status', 'GET', '/rest/dp/pvms/device/v1/migrate/data/emma/station-support'),
    ('app', 'get_emma_re_model_task', 'GET', '/rest/dp/pvms/device/v1/migrate/data/emma/task'),
    ('app', 'get_esu_info', 'GET', '/rest/neteco/bms/v1/energy-storage/bcu/bcu-data'),
    ('app', 'get_event_categories', 'GET', '/rest/dp/pvms/event/v1/event/categories'),
    ('app', 'get_event_records', 'GET', '/rest/dp/pvms/event/v1/event/records'),
    ('app', 'get_fault_list', 'GET', '/rest/dp/pvms/faultmanagement/v1/maintenance/fault-list-by-time'),
    ('app', 'get_feature_tag', 'GET', '/rest/dp/pvms/device/v1/feature/get-feature-tag'),
    ('app', 'get_grid_tariffs', 'GET', '/rest/dp/elecpriceservice/v1/ongrid-tariff'),
    ('app', 'get_h5_function_list', 'GET', None),
    ('app', 'get_h5_weather_list', 'GET', None),
    ('app', 'get_home_device_cards', 'POST', '/rest/dp/pvms/device/v1/load/homepage-cards'),
    ('app', 'get_ins_pacts_details', 'GET', '/rest/pvms/web/inspect/v1/detail'),
    ('app', 'get_ins_pacts_plant_history', 'GET', '/rest/pvms/web/inspect/v1/listhistory'),
    ('app', 'get_invite_status', 'POST', '/rest/neteco/web/organization/v2/users/get-user-reg-sts'),
    ('app', 'get_latest_shedding', 'GET', '/rest/dp/pvms/energy/storage/v1/loadshedding/current-schedule'),
    ('app', 'get_load_shedding_region', 'GET', '/rest/dp/pvms/energy/storage/v1/loadshedding/query-areas'),
    ('app', 'get_load_shedding_switch_status', 'GET', '/rest/dp/pvms/energy/storage/v1/loadshedding/switch'),
    ('app', 'get_management_item', 'GET', '/rest/pvms/web/management/v1/config/get_management_item'),
    ('app', 'get_marketing_push_operation', 'GET', '/rest/dp/pvms/dpoperation/v1/promotion/marketing-push/status'),
    ('app', 'get_message_center_info', 'GET', '/rest/dp/pvms/message/v1/message-count'),
    ('app', 'get_nation_code_list', 'GET', '/rest/dp/uidm/users/v1/getRegionCode'),
    ('app', 'get_okta_login_url', 'GET', '/rest/dp/uidm/oauth/v1/idp/saml/authorize'),
    ('app', 'get_optimizer_search_progress', 'GET', '/rest/pvms/web/device/v1/optimizer-search-progress'),
    ('app', 'get_orb_domain_remind_installer', 'GET', '/rest/dp/pvms/device/v1/oem/station-modify-connect-addr'),
    ('app', 'get_orb_domain_remind_owner', 'GET', '/rest/dp/pvms/device/v1/oem/user-modify-connect-addr'),
    ('app', 'get_organization_company_by_user', 'GET', '/rest/neteco/phoneapp/v2/fusionsolarbusiness/company/getorganizationcompanybyuser'),
    ('app', 'get_owner_auth_info', 'GET', '/rest/dp/pvms/dporganizationwebsite/v2/msp/authorization'),
    ('app', 'get_owner_auth_info_v2', 'GET', '/rest/dp/pvms/dporganizationwebsite/v2/msp/authorization/company-station'),
    ('app', 'get_param_setting_support_moc_ids', 'GET', '/rest/dp/pvms/device/v1/device-export/support-export-config-signals'),
    ('app', 'get_patrol_lists', 'GET', '/rest/pvms/web/{inspectOrDefect}/v1/listTodoProcess'),
    ('app', 'get_pcs_curr_info', 'GET', '/rest/pvms/web/business/v1/station/pcs-sycn-data'),
    ('app', 'get_pcs_dc_info', 'GET', '/rest/pvms/web/business/v1/station/pcs-station-view'),
    ('app', 'get_pcs_info', 'GET', '/rest/pvms/web/business/v1/station/pcs-basic-data'),
    ('app', 'get_pending_task_list', 'POST', '/rest/dp/pvms/organization-website/v1/approval/list'),
    ('app', 'get_physics_view_page_list', 'POST', '/rest/pvms/web/station/v1/layout/sheet/query-sheets'),
    ('app', 'get_plant_authorized_detail', 'GET', '/rest/dp/pvms/organization-website/v1/apply2authorization/{taskId}/detail'),
    ('app', 'get_plant_default_price', 'GET', '/rest/pvms/web/electricityprice/get-default-price'),
    ('app', 'get_plant_price', 'POST', '/rest/pvms/web/electricityprice/get-price'),
    ('app', 'get_privilege', 'GET', '/rest/dp/pvms/web/nbi/v2/application-privilege'),
    ('app', 'get_questionnaire', 'GET', '/rest/neteco/phoneapp/v1/fusionsolarbusiness/questionnaire'),
    ('app', 'get_region_cloud_switch', 'GET', '/rest/dp/global/router/v1/region/er/region/cloudswitch'),
    ('app', 'get_release_note_list', 'GET', '/rest/dp/pvms/releasenotes/v1/config/packages-info'),
    ('app', 'get_risk_control', 'GET', '/rest/dp/pvms/webservice/v1/validate/text-risk-control'),
    ('app', 'get_sdr_area', 'GET', '/rest/dp/pvms/station/smart-disaster/v1/area'),
    ('app', 'get_sdr_history_info', 'GET', '/rest/dp/pvms/energy/storage/v1/smart-disaster-recovery/history-warning'),
    ('app', 'get_sdr_warning_info', 'GET', '/rest/dp/pvms/energy/storage/v1/smart-disaster-recovery/current-warning'),
    ('app', 'get_shedding_basic_soc', 'GET', '/rest/dp/pvms/energy/storage/v1/loadshedding/full-soc/config'),
    ('app', 'get_shedding_open_status', 'GET', '/rest/dp/pvms/energy/storage/v1/loadshedding/enable'),
    ('app', 'get_shedding_period_soc', 'GET', '/rest/dp/pvms/energy/storage/v1/loadshedding/sharing-soc/config'),
    ('app', 'get_shedding_schedule', 'GET', '/rest/dp/pvms/energy/storage/v1/loadshedding/schedule'),
    ('app', 'get_shedding_schedule_all', 'GET', '/rest/dp/pvms/energy/storage/v1/loadshedding/schedule/all'),
    ('app', 'get_shedding_switch_v2_emma', 'POST', '/rest/dp/pvms/switch/v2/emma'),
    ('app', 'get_show_task_lists', 'GET', '/rest/pvms/web/inspect/v1/showtask'),
    ('app', 'get_station_afc_status', 'GET', '/rest/neteco/phoneapp/v2/fusionsolarbusiness/station/getAFCIState'),
    ('app', 'get_station_device_type', 'GET', '/rest/pvms/web/station/v1/overview/station-device-type'),
    ('app', 'get_station_price_new', 'GET', '/rest/dp/elecpriceservice/v1/tariff-management/stations/all-tariff/version'),
    ('app', 'get_station_support_auth', 'GET', '/rest/dp/pvms/website/v1/ownerauth/owner-auth-dn'),
    ('app', 'get_station_upgrade_status', 'GET', '/rest/dp/pvms/station/v1/station-is-upgrading'),
    ('app', 'get_storage_working_mode', 'GET', '/rest/dp/pvms/dpaiplugin/v1/aifc/storage/app/working-mode'),
    ('app', 'get_support_language_list', 'GET', '/rest/dp/pvms/pvmswebsite/v1/languages'),
    ('app', 'get_third_party_account_url', 'GET', '/rest/dp/uidm/users/v1/user/idp/info'),
    ('app', 'get_this_moment_description', 'GET', '/rest/dp/pvms/dpaiplugin/v1/aifc/scheduling-analysis/app/description'),
    ('app', 'get_time_zone_by_area', 'GET', '/rest/dp/pvms/web/timezone/v1/timezone'),
    ('app', 'get_two_verify_status_owner', 'GET', '/rest/dp/uidm/users/v1/user/security-strategy-info'),
    ('app', 'get_uniportal_login_url', 'GET', '/rest/dp/pvms/netecoorganizationservice/v1/users/uniportal-authorization'),
    ('app', 'get_unread_events_count', 'GET', '/rest/dp/pvms/event/v1/event/unread-records-count'),
    ('app', 'get_user_code', 'POST', '/rest/neteco/phoneapp/v1/authenticate/v1/getphoneverificationcode'),
    ('app', 'get_user_confirmations_clauses', 'GET', '/rest/dpcloud/privacy/v1/clauses/user/confirmations'),
    ('app', 'guest_login', 'POST', '/rest/neteco/appauthen/v1/smapp/app/experienceaccountlogin'),
    ('app', 'handle_defect_process', 'POST', '/rest/pvms/web/defect/v1/proc'),
    ('app', 'import_industry_sd_project', 'GET', '/rest/dp/pvms/station/v1/layout/layout-sync'),
    ('app', 'import_industry_sd_project_2', 'POST', '/rest/dp/pvms/station/v1/layout/layout-sync'),
    ('app', 'installer_register', 'POST', '/rest/pvms/web/company/v1/selfregister'),
    ('app', 'invite_again', 'POST', '/rest/neteco/web/config/domain/v3/power-station/create-user-by-invite'),
    ('app', 'invite_user', 'POST', '/rest/neteco/web/organization/v2/users/invite-user-into-company'),
    ('app', 'is_show_battery_signals', 'GET', '/rest/pvms/web/device/v1/is-show-battery-signals'),
    ('app', 'load_backup_history', 'POST', '/rest/dp/pvmswebservice/device/v1/hems/backup-history'),
    ('app', 'load_web_view_url', 'GET', None),
    ('app', 'login', 'POST', None),
    ('app', 'login_out', 'DELETE', '/rest/neteco/appauthen/v1/smapp/app/token'),
    ('app', 'modify_language', 'POST', '/rest/neteco/phoneapp/v1/datacenter/modifylanguagetype'),
    ('app', 'modify_pass_word', 'POST', '/rest/neteco/phoneapp/v1/authenticate/v1/modifyuserpassword'),
    ('app', 'nmi', 'POST', '/rest/pvms/web/station/v1/extend/nmi'),
    ('app', 'operation_apply_admin_detail', 'PUT', '/rest/dp/pvms/organization/v1/approval/role-change/application'),
    ('app', 'owner_invite_user', 'POST', '/rest/dp/pvms/netecoorganizationservice/v2/users/owner/invite'),
    ('app', 'post_assign_task', 'POST', '/rest/pvms/web/inspect/v1/assigntask'),
    ('app', 'post_certification_no_remind', 'POST', '/rest/dp/pvms/netecoorganizationservice/v1/company/certification-reminder'),
    ('app', 'post_task_completed', 'POST', '/rest/pvms/web/inspect/v1/task/complete'),
    ('app', 'post_task_start', 'POST', '/rest/pvms/web/inspect/v1/assigntask'),
    ('app', 'pre_opinion_type', 'GET', '/rest/pvms/web/feedback/v1/feedback/opinion-type'),
    ('app', 'pre_verify', 'GET', '/rest/neteco/appauthen/v1/smapp/app/verifycode/pre-verify'),
    ('app', 'put_marketing_push_operation', 'PUT', '/rest/dp/pvms/dpoperation/v1/promotion/marketing-push/status'),
    ('app', 'query_afci_state_query', 'POST', '/rest/dp/pvms/v2/fm/afci-state/query'),
    ('app', 'query_agree_status', 'GET', '/rest/dp/pvms/privacy/v1/privacy-terms/agreed-status'),
    ('app', 'query_ai_assistant_feature', 'GET', '/rest/dp/pvms/pvmsextwebservice/v1/ai-assistant/feature/toggle'),
    ('app', 'query_ai_assistant_functions', 'GET', '/rest/dp/pvms/pvmsextwebservice/v1/ai-assistant/functions'),
    ('app', 'query_ai_assistant_user_toggle', 'GET', '/rest/dp/pvms/pvmsextwebservice/v1/ai-assistant/users/toggle'),
    ('app', 'query_ai_energy_analysis', 'POST', '/rest/neteco/app/dpaiplugin/aifc/energyAnalysis/v1'),
    ('app', 'query_ai_energy_revenue_report', 'POST', '/rest/neteco/app/dpaiplugin/aifc/revenueReport/v1'),
    ('app', 'query_ai_revenue', 'POST', '/rest/neteco/app/dpaiplugin/aifc/queryAiRevenue/v1'),
    ('app', 'query_alarm_clear_or_sure_progress', 'GET', '/rest/neteco/phoneapp/v1/global/alarmOperationProgress'),
    ('app', 'query_alarm_count', 'GET', '/rest/pvms/fm/v1/statistic'),
    ('app', 'query_alarm_new_list', 'POST', '/rest/pvms/fm/v1/query'),
    ('app', 'query_alarm_video_list', 'POST', None),
    ('app', 'query_apk_update_info', 'POST', '/rest/pvms/web/publicapp/v1/query-app-version'),
    ('app', 'query_app_common_config', 'GET', '/rest/dp/pvms/device/v1/app/config'),
    ('app', 'query_app_url', 'GET', '/rest/pvms/web/app/v1/query-app-url'),
    ('app', 'query_area_preview_layout', 'GET', '/rest/dp/pvms/station/v1/layout/layout-pv'),
    ('app', 'query_asset_statistics', 'GET', '/rest/pvms/station/v1/asset-statistics'),
    ('app', 'query_auth_session', 'POST', '/rest/dp/uidm/oauthf/v1/authorize/session'),
    ('app', 'query_authentication_code', 'POST', '/rest/neteco/appauthen/v1/smapp/app/twofactorauthentication'),
    ('app', 'query_battery_protocol', 'GET', '/rest/dp/pvms/device/activation/v1/battery-security-protocol'),
    ('app', 'query_brand_config', 'GET', '/rest/dp/pvms/pvmswebservice/v1/configcenter/oem'),
    ('app', 'query_business_income', 'GET', '/rest/pvms/web/station/v1/overview/business-income-station'),
    ('app', 'query_cell_key_data', 'GET', '/rest/dp/pvms/business/v2/container/cell-key-data'),
    ('app', 'query_child_device_list', 'GET', '/rest/neteco/web/config/device/v1/children-list'),
    ('app', 'query_collected_user_info', 'GET', '/rest/dpcloud/privacy/v1/collection'),
    ('app', 'query_community_company_info', 'POST', '/rest/dp/organization/v2/company/get-community-company-info'),
    ('app', 'query_community_link', 'GET', '/rest/dp/pvms/netecoorganizationservice/v1/users/community-links'),
    ('app', 'query_company_by_dn', 'GET', '/rest/neteco/web/organization/v2/company'),
    ('app', 'query_company_plant_price', 'GET', '/rest/neteco/web/config/domain/v1/default-price/query-price'),
    ('app', 'query_company_share_station', 'GET', '/rest/pvms/web/sharestation/v1/query-company-by-station'),
    ('app', 'query_company_tree_data', 'GET', '/rest/neteco/web/organization/v2/tree'),
    ('app', 'query_company_tree_user_data', 'GET', '/rest/neteco/web/organization/v2/tree/select-station'),
    ('app', 'query_component_diagnosis_task_list', 'POST', '/rest/dp/pvms/component-diagnosis/v1/task/task-list'),
    ('app', 'query_config_signal', 'GET', '/rest/neteco/config/device/v1/config/config-signal'),
    ('app', 'query_control_signal', 'GET', '/rest/neteco/config/v1/monitor/config/base-control-signal'),
    ('app', 'query_copyright_duration', 'GET', '/rest/pvms/security/v1/config/copyright-duration'),
    ('app', 'query_defect', 'POST', '/rest/pvms/web/defect/v1/querydefect'),
    ('app', 'query_defect_state', 'GET', '/rest/pvms/web/defect/v1/state'),
    ('app', 'query_defect_update_task', 'GET', '/rest/neteco/web/imodbus/v1/upgrade-management/support-defect-upgrade'),
    ('app', 'query_defect_update_task_install', 'GET', '/rest/dp/devmgr/dlc/v1/upgrade/async/auth/domains'),
    ('app', 'query_defect_workflow_list_tasks', 'GET', '/rest/pvms/web/defect/v1/listTasks'),
    ('app', 'query_device_access_info', 'GET', '/rest/dp/pvms/pvmswebservice/v1/configcenter/notify-info'),
    ('app', 'query_device_alarm_detail', 'GET', '/rest/neteco/phoneapp/v1/global/alarm/app-alarm-details'),
    ('app', 'query_device_alarm_history_list', 'POST', '/rest/neteco/phoneapp/v1/global/alarm/app-alarm-list'),
    ('app', 'query_device_alarm_list', 'POST', '/rest/neteco/phoneapp/v1/global/alarm/app-alarm-list'),
    ('app', 'query_device_bind_status', 'GET', '/rest/neteco/web/imodbus/v1/sunshine/verify-device'),
    ('app', 'query_device_delete_enable', 'POST', '/rest/dp/pvms/device/v1/migrate/data/emma/can-delete'),
    ('app', 'query_device_detail_info', 'GET', '/rest/neteco/config/device/v1/config/moc-config-signal'),
    ('app', 'query_device_history_data', 'GET', '/rest/pvms/web/device/v1/device-history-data'),
    ('app', 'query_device_info', 'GET', '/rest/pvms/web/device/v1/mo-base-info'),
    ('app', 'query_device_list', 'GET', '/rest/neteco/web/config/device/v1/device-list'),
    ('app', 'query_device_property', 'POST', '/rest/neteco/web/displacement/v1/device-property-query'),
    ('app', 'query_device_real_info', 'GET', '/rest/pvms/web/device/v1/device-signals'),
    ('app', 'query_device_real_kpi', 'GET', '/rest/pvms/web/device/v1/device-real-kpi'),
    ('app', 'query_device_realtime_data', 'GET', '/rest/pvms/web/device/v1/device-realtime-data'),
    ('app', 'query_device_sample_data', 'POST', '/rest/pvms/web/station/v1/layout/device-sampling-data'),
    ('app', 'query_device_statistics_signal', 'GET', '/rest/pvms/web/device/v1/device-statistics-signal'),
    ('app', 'query_device_type_list', 'GET', '/rest/neteco/web/config/device/v1/device-moc-type'),
    ('app', 'query_disclaimer_status', 'GET', '/rest/pvms/web/privacy/v1/privacy/has-agreed'),
    ('app', 'query_dongle_sim_info', 'GET', '/rest/dp/pvms/pvmsextwebservice/v1/simcard/trafficrecharge/detail'),
    ('app', 'query_dp_config_feature', 'GET', '/rest/dp/iotdm/lifecycle/v1/swm/config/info'),
    ('app', 'query_dp_ne_log_info', 'GET', '/rest/dp/devmgr/nelog/v1/log/device/types'),
    ('app', 'query_dp_switch_state', 'GET', '/rest/dp/iotdm/web/nelog/v1/switch-state'),
    ('app', 'query_dpa_sign_info', 'GET', 'rest/dp/pvms/pvmsextwebservice/v1/dpa/contract/signinfo'),
    ('app', 'query_electric_price_chart_info', 'GET', '/rest/dp/elecpriceservice/v1/tariff/app/day-detail'),
    ('app', 'query_emma_revenue_status', 'GET', '/rest/dp/pvms/dpaiplugin/v2/aifc/app/query-god-revenue'),
    ('app', 'query_emma_status_industry', 'GET', '/rest/dp/pvms/dpaiplugin/v2/aifc/app/self-activation/pre-statement'),
    ('app', 'query_energy_base_info', 'GET', '/rest/pvms/web/device/v1/get-battery-type'),
    ('app', 'query_energy_store_is_show_soh', 'GET', '/rest/pvms/web/device/v1/is-show-soh-status'),
    ('app', 'query_energy_store_unit_info', 'GET', '/rest/pvms/web/device/v1/query-battery-dc'),
    ('app', 'query_esm_list', 'GET', '/rest/dp/pvms/business/v2/container/esm-list'),
    ('app', 'query_feature_list', 'GET', '/rest/pvms/web/app/v1/query-features'),
    ('app', 'query_guest_account', 'GET', '/rest/pvms/web/demouser/v1/check-guest'),
    ('app', 'query_has_annual_report', 'GET', '/rest/dp/pvms/annualreport/v1/annualreport/has-annualreport'),
    ('app', 'query_home_station_equivalent_hour', 'GET', '/rest/pvms/web/station/v1/station/equivalent-utilization-hours'),
    ('app', 'query_home_station_poverty_complete', 'GET', '/rest/pvms/web/station/v1/station/poverty-complete-count'),
    ('app', 'query_home_station_real_kpi', 'GET', '/rest/pvms/web/station/v1/station/total-real-kpi'),
    ('app', 'query_home_station_social_contribution', 'GET', '/rest/pvms/web/station/v1/station/social-contribution'),
    ('app', 'query_home_station_status_count', 'GET', '/rest/pvms/web/station/v1/station/station-status-count'),
    ('app', 'query_inv_and_opt', 'GET', '/rest/dp/pvms/station/v1/layout/inverter-optimizer-info'),
    ('app', 'query_is_japan', 'GET', '/rest/pvmswebservice/security/v1/config/japan-privacy-enable'),
    ('app', 'query_layout_device_tree', 'GET', '/rest/pvms/web/station/v1/layout/device-tree'),
    ('app', 'query_layout_device_tree_page', 'POST', '/rest/pvms/web/station/v1/layout/device-tree-page'),
    ('app', 'query_layout_generation', 'POST', '/rest/dp/pvms/station/v1/layout/layout-generation'),
    ('app', 'query_layout_plan_scheme', 'GET', '/rest/dp/pvms/station/v1/layout/layout-plan-scheme'),
    ('app', 'query_live_data_subscribe', 'GET', '/rest/dp/pvms/livedata/v1/subscribe'),
    ('app', 'query_live_data_support', 'GET', '/rest/dp/pvms/livedata/v1/support'),
    ('app', 'query_login_user_email_phone', 'GET', '/rest/plat/smapp/v1/users/user/contact'),
    ('app', 'query_login_user_info', 'GET', '/rest/neteco/phoneapp/v1/datacenter/getuserdetailinfo'),
    ('app', 'query_login_user_info_v2', 'POST', '/rest/dp/pvms/dporganizationwebsite/v2/users/query-info'),
    ('app', 'query_maintenance_user', 'POST', '/rest/pvms/web/appuser/v1/getonlineuser'),
    ('app', 'query_message_count', 'GET', '/rest/pvms/web/systemnote/v1/systemnoteall/noreadnote'),
    ('app', 'query_migrate_plant_list', 'GET', '/rest/dp/pvms/netecoorganizationservice/v2/migrate/owner/plant-list'),
    ('app', 'query_moc_config_signal', 'GET', '/rest/neteco/web/config/device/v1/config/query-moc-config-signal'),
    ('app', 'query_negative_price', 'GET', '/rest/dp/pvms/dpaiplugin/v1/aifc/negative-rate/app/status'),
    ('app', 'query_nmi', 'GET', '/rest/pvms/web/station/v1/extend/nmi'),
    ('app', 'query_notification', 'POST', '/rest/pvms/web/systemnote/v1/systemnoteall/usernotes'),
    ('app', 'query_one_station_real_kpi', 'GET', '/rest/pvms/web/station/v1/overview/station-real-kpi'),
    ('app', 'query_optimizer_history_data', 'GET', '/rest/pvms/web/device/v1/batch-device-history-data'),
    ('app', 'query_optimizer_info', 'GET', '/rest/pvms/web/station/v1/layout/optimizer-info'),
    ('app', 'query_permission', 'POST', '/rest/dp/pvms/dporganizationwebsite/v1/msp/options-auth'),
    ('app', 'query_phone_feature_list', 'GET', '/rest/neteco/phoneapp/v2/common/commoner'),
    ('app', 'query_pile_charge_power', 'GET', '/rest/neteco/web/homemgr/station/v1/overview/energy-balance'),
    ('app', 'query_plant_mode', 'POST', '/rest/pvms/web/station/v1/station/pv-es-mode'),
    ('app', 'query_plant_price_feature', 'GET', '/rest/dp/elecpriceservice/v1/tariff-management/stations/{dn}/feature'),
    ('app', 'query_plant_price_unit_list', 'GET', '/rest/dp/elecpriceservice/v1/currency'),
    ('app', 'query_plant_store_kp_i', 'GET', '/rest/pvms/web/business/v1/stationinfo/station-statistical-information'),
    ('app', 'query_poverty_list', 'POST', '/rest/pvms/web/poverty/v1/povertyall/listpoorweb'),
    ('app', 'query_power_use_device_list', 'GET', '/rest/dp/pvms/device/v1/load/cards'),
    ('app', 'query_price_expires_remind', 'GET', 'rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/notification'),
    ('app', 'query_private_status', 'GET', '/rest/pvms/web/privacy/v1/privacy/has-agreed'),
    ('app', 'query_project_list', 'GET', '/rest/neteco/web/config/domain/v1/smart-design/project-list'),
    ('app', 'query_project_progress', 'GET', '/rest/dp/pvms/station/v1/layout/sync-progress'),
    ('app', 'query_region_list', 'GET', '/rest/pvms/web/demouser/v1/region-list'),
    ('app', 'query_register_info_used', 'POST', '/rest/dp/pvms/organization/v1/user/check/unique'),
    ('app', 'query_register_valid_code_image', 'GET', '/rest/pvms/web/security/v1/pictureVerifyCode'),
    ('app', 'query_sdr_switch', 'GET', '/rest/dp/pvms/energy/storage/v1/smart-disaster-recovery/switch'),
    ('app', 'query_secure_policy', 'GET', '/rest/pvms/web/security/v1/policy'),
    ('app', 'query_server_point', 'POST', '/rest/pvms/web/server/v1/servermgmt/list-unforbidden-server'),
    ('app', 'query_server_time_zone_list', 'GET', '/rest/neteco/pvms/v1/timezone-management/timezone-info-list'),
    ('app', 'query_share_station_info', 'GET', '/rest/pvms/web/sharestation/v1/config-signal'),
    ('app', 'query_share_user_device_list', 'GET', '/rest/dp/pvms/charge/v1/share-devices'),
    ('app', 'query_share_user_station_list', 'GET', '/rest/dp/pvms/charge/v1/share-stations'),
    ('app', 'query_single_station_device_type_list', 'GET', '/rest/neteco/web/config/device/v1/app/device-moc-type'),
    ('app', 'query_smart_load_status', 'GET', '/rest/dp/pvms/dpaiplugin/v1/aifc/smart-load/app/status'),
    ('app', 'query_station', 'GET', '/rest/pvms/web/status/v1/stations'),
    ('app', 'query_station_ai_config', 'POST', '/rest/neteco/app/dpaiplugin/aifc/queryGodRevenue/v1'),
    ('app', 'query_station_all_config', 'GET', '/rest/pvms/station/v1/overview/station-config-all'),
    ('app', 'query_station_config', 'GET', '/rest/pvms/web/station/v1/overview/station-config'),
    ('app', 'query_station_detail', 'GET', '/rest/pvms/web/station/v1/overview/station-detail'),
    ('app', 'query_station_detail_real_kpi_chart', 'POST', '/rest/pvms/web/report/v1/station/home-station-kpi-chart'),
    ('app', 'query_station_device_upgrade', 'GET', '/rest/dp/iotdm/lifecycle/v1/app/upgrade-tasks'),
    ('app', 'query_station_diagram', 'GET', '/rest/pvms/web/station/v1/diagram'),
    ('app', 'query_station_diagram_new', 'GET', '/rest/pvms/web/station/v1/diagram'),
    ('app', 'query_station_energy_balance', 'GET', '/rest/pvms/web/station/v1/overview/energy-balance'),
    ('app', 'query_station_energy_balance_v2', 'GET', '/rest/pvms/web/station/v2/overview/energy-balance'),
    ('app', 'query_station_energy_flow', 'GET', '/rest/pvms/web/station/v1/overview/energy-flow'),
    ('app', 'query_station_energy_flow_live_data', 'GET', '/rest/pvms/web/station/v1/overview/energyflow-live'),
    ('app', 'query_station_energy_flow_refresh', 'GET', '/rest/pvms/web/station/v1/overview/energyflow-reflashconf'),
    ('app', 'query_station_energy_flow_v2', 'GET', '/rest/pvms/web/station/v2/overview/energy-flow'),
    ('app', 'query_station_energy_flow_v3', 'GET', '/rest/pvms/web/station/v3/overview/energy-flow'),
    ('app', 'query_station_kpi_data', 'GET', '/rest/pvms/web/station/v1/overview/station-kpi-data'),
    ('app', 'query_station_kpi_pk', 'GET', '/rest/pvms/web/stationkpi/v1/dns'),
    ('app', 'query_station_layout', 'GET', '/rest/pvms/web/station/v1/layout'),
    ('app', 'query_station_list', 'POST', '/rest/pvms/web/station/v1/station/station-list'),
    ('app', 'query_station_manage_list', 'GET', '/rest/neteco/web/config/domain/v1/power-station/station-list'),
    ('app', 'query_station_map_list', 'GET', '/rest/pvms/web/station/v1/station/map-station-list'),
    ('app', 'query_station_plant_price_unit', 'GET', 'rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/currency'),
    ('app', 'query_station_rate_status', 'GET', '/rest/dp/pvms/dpaiplugin/v1/aifc/dym-rate-opt/app/status'),
    ('app', 'query_station_rated_power_limit', 'POST', '/rest/neteco/web/config/domain/v3/power-station/check-threshold'),
    ('app', 'query_station_roof', 'GET', '/rest/dp/pvms/station/v1/layout/buildings'),
    ('app', 'query_station_running_status', 'GET', '/rest/dp/pvms/station/v1/overview/running-status'),
    ('app', 'query_station_status_list', 'GET', '/rest/pvms/web/status/v1/advanced/app'),
    ('app', 'query_station_weathers', 'GET', '/rest/pvms/web/weather/v1/station-weathers'),
    ('app', 'query_support_auto_upgrade', 'POST', '/rest/neteco/web/imodbus/v1/upgrade-management/support-auto-upgrade'),
    ('app', 'query_task_station_list', 'POST', '/rest/pvms/web/inspect/v1/mo'),
    ('app', 'query_unbind_area', 'GET', '/rest/dp/pvms/station/v1/station-unbound-area'),
    ('app', 'query_user_by_plant', 'GET', '/rest/neteco/phoneapp/v2/fusionsolarbusiness/users/queryUserBySiteDn'),
    ('app', 'query_user_company_role_list', 'GET', '/rest/neteco/web/organization/v2/role/company'),
    ('app', 'query_user_current_company', 'GET', '/rest/neteco/web/organization/v2/company/current'),
    ('app', 'query_user_detail_info', 'GET', '/rest/neteco/web/organization/v2/users/{userId}'),
    ('app', 'query_user_manager_list', 'GET', '/rest/neteco/web/organization/v2/users'),
    ('app', 'query_user_manager_list_v2', 'POST', '/rest/dp/pvms/dporganizationwebsite/v2/users/query'),
    ('app', 'query_user_operation_set', 'GET', '/rest/neteco/phoneapp/v1/authenticate/v1/queryOperationSet'),
    ('app', 'query_user_operator_permission', 'POST', '/rest/neteco/phoneapp/v1/datacenter/roleopers'),
    ('app', 'query_verify_code', 'POST', '/rest/dp/uidm/auth/v3/send-verify-code'),
    ('app', 'query_verify_code_2', 'POST', '/rest/neteco/appauthen/v1/smapp/app/verifycode'),
    ('app', 'query_workflow_defect_user_ids', 'POST', '/rest/pvms/web/{defectOrInspect}/v1/getTaskUser'),
    ('app', 'query_workflow_list_tasks', 'GET', '/rest/pvms/web/inspect/v1/listTasks'),
    ('app', 'query_zone_list', 'GET', '/rest/pvms/web/station/v1/station/area-list'),
    ('app', 'query_zone_list_v3', 'GET', '/rest/dp/pvms/dporganizationwebsite/v3/company/area-list'),
    ('app', 're_invite_station_user', 'POST', '/rest/dp/pvms/netecoorganizationservice/v2/users/invite-enterprise-user'),
    ('app', 'read_notification', 'GET', '/rest/pvms/web/systemnote/v1/systemnoteall/note'),
    ('app', 'recover_station_connect', 'POST', '/rest/dp/pvms/station/v1/connection'),
    ('app', 'remote_on_off', 'GET', '/rest/pvms/web/management/v1/config/remote_on_off'),
    ('app', 'report_app_user_log_out', 'POST', '/rest/pvms/web/appuser/v1/logout'),
    ('app', 'request_defect_detail', 'POST', '/rest/pvms/web/defect/v1/list'),
    ('app', 'request_list_item_report', 'GET', '/rest/pvms/web/inspect/v1/listhistory'),
    ('app', 'request_zone_info', 'GET', 'rest/dpcloud/tenant/web/v1/zone-list'),
    ('app', 'reset_credential', 'PUT', '/rest/dp/pvms/web/nbi/v2/application-credential'),
    ('app', 'reset_pwd', 'PUT', '/rest/pvms/web/security/v1/value'),
    ('app', 'reset_user_pwd', 'PUT', '/rest/neteco/web/organization/v2/users/{user-id}/value'),
    ('app', 'revoke_auth', 'DELETE', '/rest/dp/pvms/web/nbi/v1/north-app/auth/oauth2/auth-info'),
    ('app', 'save_opinion', 'POST', '/rest/pvms/web/feedback/v1/feedback/save-opinion'),
    ('app', 'save_station_kpi_config', 'POST', '/rest/pvms/web/station/v1/overview/station-config'),
    ('app', 'save_station_layout', 'POST', '/rest/pvms/web/station/v1/layout'),
    ('app', 'send_and_check_verify_code', 'POST', '/rest/plat/smapp/v1/users/verification-code'),
    ('app', 'send_apply_verify_code', 'POST', '/rest/dp/pvms/dporganizationwebsite/v2/users/verify-code'),
    ('app', 'send_email_phone_code', 'POST', '/rest/pvms/web/company/v1/sendemail'),
    ('app', 'send_or_auth_email_verify_code', 'POST', '/rest/pvms/web/security/v1/verification_code'),
    ('app', 'set_ai_assistant_user_toggle', 'PUT', '/rest/dp/pvms/pvmsextwebservice/v1/ai-assistant/users/toggle'),
    ('app', 'set_ai_enable', 'POST', '/rest/neteco/app/dpaiplugin/aifc/switch/v1'),
    ('app', 'set_ai_enable_v2', 'POST', '/rest/dp/pvms/dpaiplugin/v2/aifc/app/switch'),
    ('app', 'set_ai_enable_v2_with_message', 'POST', '/rest/dp/pvms/dpaiplugin/v2/aifc/app/switch'),
    ('app', 'set_auth_info_detail_item_status', 'PUT', '/rest/dp/pvms/web/nbi/v1/north-app/auth/oauth2/auth-info'),
    ('app', 'set_auto_receive_policy', 'POST', '/rest/dp/pvms/event/v1/event/auto-receive-policy'),
    ('app', 'set_charge_config_info', 'POST', '/rest/neteco/web/homemgr/v1/device/set-config-info'),
    ('app', 'set_config_signals', 'POST', '/rest/pvms/web/device/v1/deviceExt/set-config-signals'),
    ('app', 'set_control_signal', 'POST', '/rest/neteco/config/v1/monitor/config/set-control-signal'),
    ('app', 'set_custom_operation_msg_read', 'POST', '/rest/dp/pvms/dpoperation/message/v1/operation-msg/hasread'),
    ('app', 'set_event_has_read', 'POST', '/rest/dp/pvms/event/v1/event/hasread'),
    ('app', 'set_grid_tariffs', 'PUT', '/rest/dp/elecpriceservice/v1/ongrid-tariff'),
    ('app', 'set_load_shedding_region', 'POST', '/rest/dp/pvms/energy/storage/v1/loadshedding/query-areas'),
    ('app', 'set_load_shedding_switch_status', 'POST', '/rest/dp/pvms/energy/storage/v1/loadshedding/switch'),
    ('app', 'set_multi_signals', 'POST', '/rest/dp/pvms/device/v1/device-ext/multi-signals'),
    ('app', 'set_negative_price', 'POST', '/rest/dp/pvms/dpaiplugin/v1/aifc/negative-rate/app/switch'),
    ('app', 'set_orb_domain_remind_installer', 'POST', '/rest/dp/pvms/device/v1/oem/station-modify-connect-addr'),
    ('app', 'set_orb_domain_remind_owner', 'POST', '/rest/dp/pvms/device/v1/oem/user-modify-connect-addr'),
    ('app', 'set_price_expires_remind', 'PUT', 'rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/notification'),
    ('app', 'set_sdr_config', 'POST', '/rest/dp/pvms/energy/storage/v1/smart-disaster-recovery/switch'),
    ('app', 'set_shedding_basic_soc', 'POST', '/rest/dp/pvms/energy/storage/v1/loadshedding/full-soc/config'),
    ('app', 'set_shedding_period_soc', 'POST', '/rest/dp/pvms/energy/storage/v1/loadshedding/sharing-soc/config'),
    ('app', 'set_signal_info', 'POST', '/rest/neteco/config/device/v1/config/set-signal'),
    ('app', 'set_signal_info_power_station', 'POST', '/rest/neteco/web/config/domain/v1/power-station/set-signal'),
    ('app', 'set_signal_with_auth_code', 'POST', '/rest/dp/pvms/device/v1/universal/set-signal-with-auth'),
    ('app', 'set_signal_with_random_val', 'POST', '/rest/neteco/config/device/v1/config/set-signal-with-randomval'),
    ('app', 'set_station_plant_price_unit', 'PUT', 'rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/currency'),
    ('app', 'set_store_lock_config', 'POST', '/rest/dp/pvms/dpaiplugin/v1/aifc/storage-lock/app/config-lock'),
    ('app', 'set_two_step_verify', 'PUT', '/rest/dp/pvms/netecoorganizationservice/v1/users/two-step-verify'),
    ('app', 'sign_clauses', 'POST', '/rest/dpcloud/privacy/v1/clauses/confirmations'),
    ('app', 'sign_emma_status_industry', 'POST', '/rest/dp/pvms/dpaiplugin/v2/aifc/app/self-activation/sign-statement'),
    ('app', 'sort_power_use_device', 'PUT', '/rest/dp/pvms/device/v1/load/cards'),
    ('app', 'start_charge', 'POST', '/rest/neteco/web/homemgr/v1/charger/charge/start-charge'),
    ('app', 'start_opt_search', 'POST', '/rest/pvms/web/device/v1/start-optimizer-search'),
    ('app', 'station_invite_user', 'GET', '/rest/dp/pvms/netecoorganizationservice/v1/users/invite/country'),
    ('app', 'station_invite_user_info', 'GET', '/rest/dp/pvms/netecoorganizationservice/v2/users/owner/invite-info'),
    ('app', 'stop_charge', 'POST', '/rest/neteco/web/homemgr/v1/charger/charge/stop-charge'),
    ('app', 'submit_activation', 'POST', '/rest/pvms/web/device/v1/activation/submit'),
    ('app', 'submit_assign_task', 'POST', '/rest/pvms/web/inspect/v1/assigntask'),
    ('app', 'sync_signal_info', 'POST', '/rest/pvms/web/device/v1/sync-device-signals'),
    ('app', 'sys_about_info', 'GET', '/rest/pvms/web/sysparamset/v1/sysabout/sys-aboutinfo'),
    ('app', 'tree_select_station_v1', 'POST', '/rest/dp/pvms/organization/v1/select-station'),
    ('app', 'tree_v1', 'POST', '/rest/dp/pvms/organization/v1/tree'),
    ('app', 'un_bind_device', 'POST', '/rest/neteco/web/imodbus/v1/sunshine/unbind-devices'),
    ('app', 'un_bind_third_party_account_url', 'POST', '/rest/dp/uidm/oauth/v1/idp/unbound-third-account'),
    ('app', 'unbind_station_user', 'POST', '/rest/dp/pvms/netecoorganizationservice/v2/users/owner/unbind'),
    ('app', 'up_load_file', 'POST', None),
    ('app', 'up_load_file_2', 'POST', '/rest/pvms/web/feedback/v1/feedback/uploadFile'),
    ('app', 'up_load_file_3', 'POST', '/rest/pvms/web/station/v1/station/upload-logo'),
    ('app', 'up_load_file_progress', 'POST', None),
    ('app', 'update_addition_tariff', 'PUT', '/rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/addition-tariff'),
    ('app', 'update_basic_tariff', 'PUT', '/rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/basic-tariff'),
    ('app', 'update_bill_date', 'PUT', '/rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/tariffs/{vid}/bill-date'),
    ('app', 'update_charge_task', 'PUT', '/rest/neteco/web/homemgr/v1/upgrade/operate-tasks'),
    ('app', 'update_collected_user_info', 'POST', '/rest/dpcloud/privacy/v1/collection'),
    ('app', 'update_declare_read_status', 'POST', '/rest/dp/pvms/privacy/v1/sign/update-agree-status'),
    ('app', 'update_defect', 'POST', '/rest/pvms/web/defect/v1/updatedefect'),
    ('app', 'update_device_remote_upgrade_permission_status', 'POST', '/rest/dp/pvms/netecoorganizationservice/v1/users/installer-auth-upgrade'),
    ('app', 'update_diagram_position', 'POST', '/rest/pvms/web/station/v1/diagram/update-diagram-position'),
    ('app', 'update_disclaimer_status_post', 'POST', '/rest/pvms/web/privacy/v1/privacy/update-agree-status'),
    ('app', 'update_energy_tariff', 'PUT', '/rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/energy-tariff'),
    ('app', 'update_history_summary', 'POST', '/rest/neteco/phoneapp/v1/fusionsolarbusiness/summary/create_report_summary_task'),
    ('app', 'update_layout_sheet_name', 'PUT', '/rest/pvms/web/station/v1/layout/sheet/update-sheet'),
    ('app', 'update_login_user_email_phone', 'POST', '/rest/neteco/phoneapp/v1/authenticate/v1/modifyuserencontactinfors'),
    ('app', 'update_msg_receipt', 'POST', '/rest/neteco/phoneapp/v2/fusionsolarbusiness/pushmessage/messageReceipt'),
    ('app', 'update_owner_auth', 'POST', '/rest/dp/pvms/dporganizationwebsite/v2/msp/authorization'),
    ('app', 'update_paymen_period', 'PUT', '/rest/dp/elecpriceservice/v1/purchase-tariff/stations/{dn}/tariffs/{vid}/payment-period'),
    ('app', 'update_plant_price', 'POST', '/rest/pvms/web/electricityprice/update-price'),
    ('app', 'update_private_status', 'GET', '/rest/pvms/web/privacy/v1/privacy/update-agree-status'),
    ('app', 'update_private_status_post', 'POST', '/rest/pvms/web/privacy/v1/privacy/update-agree-status'),
    ('app', 'update_signals', 'POST', '/rest/neteco/web/config/device/v1/update-signals'),
    ('app', 'update_station_roof', 'PUT', '/rest/dp/pvms/station/v1/layout/buildings'),
    ('app', 'update_stations', 'PUT', '/rest/neteco/web/organization/v2/users?ownerAuth=true'),
    ('app', 'update_user_avatar', 'GET', '/rest/neteco/web/organization/v2/userext/valid-user-avatar'),
    ('app', 'update_user_info', 'PUT', '/rest/neteco/web/organization/v2/users/{userId}'),
    ('app', 'upgrade_activation', 'POST', '/rest/pvms/web/device/v1/activation/upgrade'),
    ('app', 'user_change_country', 'PUT', 'rest/dp/uidm/users/v1/user/nationalCode'),
    ('app', 'user_permission_transfer', 'POST', '/rest/dp/pvms/netecoorganizationservice/v2/users/owner/transfer/right'),
    ('app', 'user_right', 'GET', '/rest/neteco/web/organization/v2/users/{userId}/right'),
    ('app', 'valid_image_code', 'POST', '/rest/pvms/web/security/v1/prevalidverifycode'),
    ('app', 'valid_up_file', 'POST', None),
    ('charger', 'auth_confirm_auth', 'POST', '/rest/neteco/web/homemgr/v1/charger/auth/confirm-auth'),
    ('charger', 'auth_query_charge_auth_switch', 'GET', '/rest/neteco/web/homemgr/v1/charger/auth/query-charge-auth-switch'),
    ('charger', 'auth_set_charge_auth_switch', 'POST', '/rest/neteco/web/homemgr/v1/charger/auth/set-charge-auth-switch'),
    ('charger', 'challenge_auth_hash', 'POST', '/rest/neteco/web/homemgr/v1/device/firstlogin/challenge/auth-hash'),
    ('charger', 'charge_record_export', 'POST', '/rest/neteco/web/homemgr/v1/charger/charge-record/export'),
    ('charger', 'charger_list_charge_record', 'POST', '/rest/neteco/web/homemgr/v2/charger/list-charge-record'),
    ('charger', 'config_set_signal', 'POST', '/rest/neteco/config/device/v1/config/set-signal'),
    ('charger', 'create_live_data_subscribe', 'POST', '/rest/dp/pvms/livedata/v1/subscribe'),
    ('charger', 'device_charge_livedata', 'POST', '/rest/dp/web/homemgr/v1/charger/device/charge-livedata'),
    ('charger', 'device_children_list', 'GET', '/rest/neteco/web/config/device/v1/children-list'),
    ('charger', 'device_device_list', 'GET', '/rest/neteco/web/config/device/v1/device-list'),
    ('charger', 'device_get_config_info', 'POST', '/rest/neteco/web/homemgr/v1/device/get-config-info'),
    ('charger', 'device_get_realtime_info', 'POST', '/rest/neteco/web/homemgr/v1/device/get-realtime-info'),
    ('charger', 'device_query_process_data', 'POST', '/rest/neteco/web/homemgr/v1/charger/device/query-process-data'),
    ('charger', 'device_set_config_info', 'POST', '/rest/neteco/web/homemgr/v1/device/set-config-info'),
    ('charger', 'device_station_power', 'GET', '/rest/pvms/web/device/v1/station-power'),
    ('charger', 'device_sync_device_signals', 'POST', '/rest/pvms/web/device/v1/sync-device-signals'),
    ('charger', 'get_alarm_reasons', 'POST', '/rest/pvms/fm/v1/query/csns'),
    ('charger', 'get_charge_feature', 'POST', '/rest/dp/web/homemgr/v1/charger/device/chargepile-features'),
    ('charger', 'get_charge_status', 'POST', '/rest/neteco/web/homemgr/v1/charger/status/charge-status'),
    ('charger', 'plan_config_plan', 'POST', '/rest/neteco/web/homemgr/v1/charger/plan/config-plan'),
    ('charger', 'plan_next_trip', 'GET', '/rest/neteco/web/homemgr/v1/charger/plan/next-trip'),
    ('charger', 'plan_next_trip_2', 'POST', '/rest/neteco/web/homemgr/v1/charger/plan/next-trip'),
    ('charger', 'plan_query_plan', 'GET', '/rest/neteco/web/homemgr/v1/charger/plan/query-plan'),
    ('charger', 'query_alarm_new_list', 'POST', '/rest/pvms/fm/v1/query'),
    ('charger', 'query_live_data_support', 'GET', '/rest/dp/pvms/livedata/v1/support'),
    ('charger', 'query_share_user_device_list', 'GET', '/rest/dp/pvms/charge/v1/share-devices'),
    ('charger', 'scene_enable_work_scene', 'POST', '/rest/pvms/web/trialuse/v1/scene/enable-work-scene'),
    ('charger', 'scene_precautions_info', 'GET', '/rest/pvms/web/trialuse/v1/scene/precautions-info'),
    ('charger', 'scene_work_scene_status', 'POST', '/rest/pvms/web/trialuse/v1/scene/work-scene-status'),
    ('charger', 'start_charge', 'POST', '/rest/neteco/web/homemgr/v1/charger/charge/start-charge'),
    ('charger', 'stop_charge', 'POST', '/rest/neteco/web/homemgr/v1/charger/charge/stop-charge'),
    ('charger', 'sysabout_sys_aboutinfo', 'GET', '/rest/pvms/web/sysparamset/v1/sysabout/sys-aboutinfo'),
    ('charger_station', 'overview_energy_balance', 'GET', '/rest/neteco/web/homemgr/station/v1/overview/energy-balance'),
    ('charger_station', 'overview_energy_balance_2', 'GET', '/rest/neteco/web/homemgr/station/v2/overview/energy-balance'),
    ('charger_station', 'overview_energy_balance_3', 'GET', '/rest/pvms/web/station/v3/overview/energy-balance'),
    ('charger_station', 'overview_one_station_income_chart', 'GET', '/rest/pvms/web/station/v1/overview/one-station-income-chart'),
    ('charger_station', 'query_home_station_social_contribution', 'GET', '/rest/pvms/web/station/v1/station/social-contribution'),
    ('charger_station', 'query_one_station_real_kpi', 'GET', '/rest/pvms/web/station/v1/overview/station-real-kpi'),
    ('charger_station', 'query_station_detail_real_kpi_chart', 'POST', '/rest/pvms/web/report/v1/station/home-station-kpi-chart'),
    ('charger_station', 'query_station_energy_balance', 'GET', '/rest/pvms/web/station/v1/overview/energy-balance'),
    ('charger_station', 'query_station_energy_balance_v2', 'GET', '/rest/pvms/web/station/v2/overview/energy-balance'),
    ('config', 'get_common_info_asp', 'GET', '/get_common_info.asp'),
    ('config', 'get_common_info_asp_2', 'GET', '/get_common_info.asp'),
    ('config', 'get_intelligent_power_config_asp', 'GET', '/get_intelligent_power_config.asp'),
    ('config', 'get_monitor_service_status_asp', 'GET', '/get_monitor_service_status.asp'),
    ('config', 'get_open_site_finish_flag_asp', 'GET', '/get_open_site_finish_flag.asp'),
    ('config', 'get_open_site_info_asp', 'GET', '/get_open_site_info.asp'),
    ('config', 'get_setup_info_asp', 'POST', '/get_setup_info.asp'),
    ('config', 'get_version_info_asp', 'GET', '/get_version_info.asp'),
    ('config', 'set_monitor_info_asp', 'POST', '/set_monitor_info.asp'),
    ('config', 'set_signals_info_asp', 'POST', '/set_signals_info.asp'),
    ('device', 'newsite_subnet_tree', 'GET', '/rest/neteco/phoneapp/v1/newsite/subnet-tree'),
    ('device', 'ota_upgrade_tasks_query_type_wait_confirm', 'GET', '/rest/dp/ota/v1/upgrade-tasks?queryType=waitConfirm'),
    ('device', 'signal_sampling_signal', 'GET', '/rest/neteco/monitor/v1/signal/sampling-signal'),
    ('device', 'signal_sampling_signal_2', 'POST', '/rest/neteco/phoneapp/v1/powermate/device/signal/sampling-signal'),
    ('device', 'sunshine_search_register_info', 'GET', '/rest/neteco/phoneapp/v1/powermate/device/sunshine/search-register-info'),
    ('device', 'sunshine_verify_register_info', 'GET', '/rest/neteco/phoneapp/v2/commonbusiness/sunshine/verify-register-info'),
    ('device', 'upgradetask_tasks', 'GET', '/rest/neteco/swm/v1/upgradetask/tasks'),
    ('download_apk', 'download_apk', 'GET', None),
    ('dp_cloud_user', 'users_accountinfo', 'GET', '/rest/dpcloud/usermgnt/er/v1/users/accountinfo'),
    ('dp_cloud_user', 'users_basicprofile', 'GET', '/rest/dpcloud/usermgnt/er/v1/users/basicprofile'),
    ('dp_cloud_user', 'users_personalinfo', 'GET', '/rest/dpcloud/usermgnt/er/v1/users/personalinfo'),
    ('fcom_alarm', 'fm_query', 'POST', '/rest/pvms/fm/v1/query'),
    ('fcom_alarm', 'query_alarms', 'POST', '/rest/dp/unifm/dpunifmservice/v1/auth/alarm/query/alarms'),
    ('fcom_alarm', 'query_csns', 'POST', '/rest/pvms/fm/v1/query/csns'),
    ('fcom_alarm', 'query_detail', 'POST', '/rest/dp/unifm/dpunifmservice/v1/auth/alarm/query/detail'),
    ('file_manager', 'a', 'GET', None),
    ('function_request', 'service_config', 'GET', '/rest/dp/pvms/app/v1/service/config'),
    ('function_request', 'service_config_2', 'GET', '/rest/dp/pvms/app/v2/service/config'),
    ('function_request', 'service_config_3', 'GET', '/rest/dp/pvms/app/v3/service/config'),
    ('general', 'app_msgtoken', 'DELETE', '/rest/neteco/dppush/v1/app/msgtoken'),
    ('general', 'app_msgtoken_2', 'DELETE', '/rest/neteco/dppush/v1/app/msgtoken'),
    ('general', 'app_msgtoken_3', 'POST', '/rest/neteco/dppush/v1/app/msgtoken'),
    ('general', 'app_msgtoken_4', 'POST', '/rest/neteco/dppush/v1/app/msgtoken'),
    ('general', 'authenticate_gettopic', 'POST', '/rest/neteco/phoneapp/v1/authenticate/v1/gettopic'),
    ('general', 'authenticate_gettopic_2', 'POST', '/rest/neteco/phoneapp/v1/authenticate/v1/gettopic'),
    ('general', 'commonbusiness_get_network_management_env_infors', 'GET', '/rest/neteco/phoneapp/v2/commonbusiness/getNetworkManagementEnvInfors'),
    ('general', 'd', 'GET', None),
    ('general', 'device_info_device_id', 'DELETE', '/rest/dp/mp/mp-app/v1/device-info/{device_id}'),
    ('general', 'device_info_device_id_2', 'DELETE', '/rest/dp/mp/mp-app/v1/device-info/{device_id}'),
    ('general', 'env_deploy_location', 'GET', '/rest/dp/organization/v5/env/deploy-location'),
    ('general', 'mp_app_device_info', 'POST', '/rest/dp/mp/mp-app/v1/device-info'),
    ('general', 'mp_app_device_info_2', 'POST', '/rest/dp/mp/mp-app/v1/device-info'),
    ('general', 'security_install_language', 'GET', '/rest/netecophoneappservice/powermate/security/v1/install-language'),
    ('i_package', 'houp_search', 'POST', '/rest/dp/cloud/v1/upgrade/houp/search'),
    ('i_package', 'lifecycle_config', 'GET', '/rest/dp/iotdm/lifecycle/v1/config'),
    ('monitor', 'get_app_res_descript_string_asp', 'GET', '/get_app_res_descript_string.asp'),
    ('monitor', 'get_business_monitor_info_asp', 'GET', '/get_business_monitor_info.asp'),
    ('monitor', 'get_fault_log_info_asp', 'POST', '/get_fault_log_info.asp'),
    ('monitor', 'get_home_status_info_asp', 'GET', '/get_home_status_info.asp'),
    ('monitor', 'get_monitor_info_asp', 'GET', '/get_monitor_info.asp'),
    ('monitor', 'get_monitor_info_by_para_asp', 'GET', '/get_monitor_info_by_para.asp'),
    ('platform', 'action_export_history_file', 'POST', '/action/exportHistoryFile'),
    ('platform', 'action_get_monitor_func_config', 'POST', '/action/getMonitorFuncConfig'),
    ('platform', 'action_set_time_info', 'POST', '/action/setTimeInfo'),
    ('platform', 'action_set_time_zone', 'POST', '/action/setTimeZone'),
    ('platform', 'action_upload_crl_file_module_type_5_bin_module_id_28', 'POST', '/action/uploadCRLFile?moduleType=5&binModuleId=28'),
    ('platform', 'action_upload_differential_file', 'POST', '/action/uploadDifferentialFile'),
    ('platform', 'action_upload_file', 'POST', '/action/uploadFile'),
    ('platform', 'action_upload_file_2', 'POST', '/action/uploadFile'),
    ('platform', 'action_upload_neteco_ca_file', 'POST', '/action/uploadNetecoCAFile'),
    ('platform', 'action_upload_unifiedfile', 'POST', '/action/uploadUnifiedfile'),
    ('platform', 'clear_export_info_asp', 'GET', '/clear_export_info.asp'),
    ('platform', 'file', 'GET', '/{file}'),
    ('platform', 'file_2', 'GET', '/{file}'),
    ('platform', 'get_app_software_version_asp', 'GET', '/get_app_software_version.asp'),
    ('platform', 'get_cert_info_asp', 'GET', '/get_cert_info.asp'),
    ('platform', 'get_common_info_asp', 'POST', '/get_common_info.asp'),
    ('platform', 'get_data_export_tarname_asp', 'GET', '/get_data_export_tarname.asp'),
    ('platform', 'get_elable_info_asp', 'GET', '/get_elable_info.asp'),
    ('platform', 'get_elable_tip_asp', 'GET', '/get_elable_tip.asp'),
    ('platform', 'get_export_info_asp', 'GET', '/get_export_info.asp'),
    ('platform', 'get_export_start_asp', 'GET', '/get_export_start.asp'),
    ('platform', 'get_export_start_asp_2', 'POST', '/get_export_start.asp'),
    ('platform', 'get_mib_export_tarname_asp', 'GET', '/get_mib_export_tarname.asp'),
    ('platform', 'get_monitor_config_info_asp', 'GET', '/get_monitor_config_info.asp'),
    ('platform', 'get_monitor_info_asp', 'POST', '/get_monitor_info.asp'),
    ('platform', 'get_signal_value', 'POST', '/get_signal_value.asp'),
    ('platform', 'get_site_info', 'POST', '/get_site_info.asp'),
    ('platform', 'get_start_export_file_with_attribute_asp', 'POST', '/get_start_export_file_with_attribute.asp'),
    ('platform', 'get_sys_time_info_asp', 'POST', '/get_sys_time_info.asp'),
    ('platform', 'get_sys_timezone_asp', 'POST', '/get_sys_timezone.asp'),
    ('platform', 'get_update_info_asp', 'GET', '/get_update_info.asp'),
    ('platform', 'get_update_info_ex_asp', 'GET', '/get_update_info_ex.asp'),
    ('platform', 'get_version_info_asp', 'POST', '/get_version_info.asp'),
    ('platform', 'pre_update_prepare_asp', 'POST', '/pre_update_prepare.asp'),
    ('saas_login', 'get_type', 'GET', '/rest/dp/organization/v5/statement/get/{type}'),
    ('saas_login', 'picture_code_pre_verify', 'POST', '/rest/dp/organization/v5/picture-code/preVerify'),
    ('saas_login', 'query_secure_policy', 'GET', '/rest/dp/organization/v5/user/value-policy'),
    ('saas_login', 'sign_type', 'POST', '/rest/dp/organization/v5/statement/sign/{type}'),
    ('saas_login', 'statement_need_sign', 'GET', '/rest/dp/organization/v5/statement/need-sign'),
    ('saas_login', 'user_change_value', 'POST', '/rest/dp/organization/v5/user/change-value'),
    ('saas_login', 'user_check', 'POST', '/rest/dp/organization/v5/user/check'),
    ('saas_login', 'user_check_identity', 'POST', '/rest/dp/organization/v5/user/check-identity'),
    ('saas_login', 'user_check_value', 'POST', '/rest/dp/organization/v5/user/check-value'),
    ('saas_login', 'user_login', 'POST', '/rest/dp/organization/v5/user/login'),
    ('saas_login', 'user_need_pic_code', 'GET', '/rest/dp/organization/v5/user/need-pic-code'),
    ('saas_login', 'user_register', 'POST', '/rest/dp/organization/v5/user/register'),
    ('saas_login', 'user_register_enable', 'GET', '/rest/dp/organization/v5/user/register-enable'),
    ('saas_login', 'user_reset_value', 'POST', '/rest/dp/organization/v5/user/reset-value'),
    ('saas_login', 'verification_code_check', 'POST', '/rest/dp/organization/v5/verification-code/check'),
    ('saas_login', 'verification_code_picture', 'GET', '/rest/dp/organization/v5/verification-code/picture'),
    ('saas_login', 'verification_code_type', 'POST', '/rest/dp/organization/v5/verification-code/{type}'),
    ('signal', 'action_fsu_vpn_config', 'POST', '/action/FsuVPNConfig'),
    ('signal', 'action_recover_config', 'POST', '/action/recoverConfig'),
    ('signal', 'action_set_app_ip_info', 'POST', '/action/setAppIpInfo'),
    ('signal', 'action_set_backp_ip_info', 'POST', '/action/setBackpIpInfo'),
    ('signal', 'action_set_camera_ip_info', 'POST', '/action/setCameraIpInfo'),
    ('signal', 'action_set_dry_contact_info', 'POST', '/action/setDryContactInfo'),
    ('signal', 'action_set_ip_info', 'POST', '/action/setIpInfo'),
    ('signal', 'action_set_nat_router_info', 'POST', '/action/setNatRouterInfo'),
    ('signal', 'action_set_negotiate_enable_status', 'POST', '/action/setNegotiateEnableStatus'),
    ('signal', 'action_set_neteco_info', 'POST', '/action/setNetecoInfo'),
    ('signal', 'action_set_network_comm_mode_info', 'POST', '/action/SetNetworkCommModeInfo'),
    ('signal', 'action_set_network_para', 'POST', '/action/setNetworkPara'),
    ('signal', 'action_set_platform_param', 'POST', '/action/setPlatformParam'),
    ('signal', 'action_set_re_challenge_info', 'POST', '/action/SetReChallengeInfo'),
    ('signal', 'action_set_serial_port_info', 'POST', 'action/setSerialPortInfo'),
    ('signal', 'action_set_serial_port_mode', 'POST', '/action/setSerialPortMode'),
    ('signal', 'action_set_site_name', 'POST', '/action/setSiteName'),
    ('signal', 'action_set_vlan_info', 'POST', '/action/setVlanInfo'),
    ('signal', 'action_setbrige_ip_info', 'POST', '/action/setbrigeIpInfo'),
    ('signal', 'config_drycontact_asp', 'GET', '/config_drycontact.asp'),
    ('signal', 'config_neteco_asp', 'GET', '/config_neteco.asp'),
    ('signal', 'config_serialport_asp', 'GET', '/config_serialport.asp'),
    ('signal', 'config_system_ip_asp', 'GET', '/config_system_ip.asp'),
    ('signal', 'd', 'POST', None),
    ('signal', 'device_get_singal_values', 'POST', '/rest/neteco/phoneapp/v2/commonbusiness/device/getSingalValues'),
    ('signal', 'get_backup_info_ip_asp', 'GET', 'get_backup_info_ip.asp'),
    ('signal', 'get_bport_batchinfo_for_liveapp_asp', 'POST', '/get_bport_batchinfo_for_liveapp.asp'),
    ('signal', 'get_controller_type', 'GET', '/get_controller_type.asp'),
    ('signal', 'get_gprs_info_asp', 'GET', '/get_gprs_info.asp'),
    ('signal', 'get_monitor_info_asp', 'GET', '/get_monitor_info.asp'),
    ('signal', 'get_neteco_info_asp', 'GET', '/get_neteco_info.asp'),
    ('signal', 'get_platform_param_asp', 'GET', '/get_platform_param.asp'),
    ('signal', 'get_recert_enable_asp', 'POST', '/get_recert_enable.asp'),
    ('signal', 'get_setup_para_info_asp', 'POST', '/get_setup_para_info.asp'),
    ('signal', 'get_signal_value', 'POST', '/get_signal_value.asp'),
    ('signal', 'get_site_info', 'POST', '/get_site_info.asp'),
    ('signal', 'get_software_package_name_asp', 'POST', '/get_software_package_name.asp'),
    ('signal', 'get_suport_gprs_asp', 'GET', '/get_suport_gprs.asp'),
    ('signal', 'get_sys_ip_and_dns_asp', 'POST', '/get_sys_ip_and_dns.asp'),
    ('signal', 'get_sys_ip_asp', 'POST', '/get_sys_ip.asp'),
    ('signal', 'get_system_support_fe_asp', 'GET', '/get_system_support_FE.asp'),
    ('signal', 'get_token', 'GET', '/get_csrf_info.asp'),
    ('signal', 'get_u32_signal_value_asp', 'POST', '/get_u32_signal_value.asp'),
    ('signal', 'get_vlan_para_info_asp', 'POST', '/get_vlan_para_info.asp'),
    ('signal', 'get_wiring_config_info_asp', 'GET', '/get_wiring_config_info.asp'),
    ('signal', 'pdu_get_alarm_cfg_asp', 'GET', '/pdu_get_alarm_cfg.asp'),
    ('signal', 'set_bport_batchinfo_for_liveapp_asp', 'POST', '/set_bport_batchinfo_for_liveapp.asp'),
    ('signal', 'set_monitor_info_asp', 'GET', '/set_monitor_info.asp'),
    ('signal', 'set_monitor_info_asp_2', 'POST', '/set_monitor_info.asp'),
    ('signal', 'set_monitor_info_asp_3', 'POST', '/set_monitor_info.asp'),
    ('signal', 'set_wifi_comp_para_asp', 'POST', '/set_wifi_comp_para.asp'),
    ('signal', 'set_wiring_config_info_asp', 'POST', '/set_wiring_config_info.asp'),
    ('site', 'cloud_service_device_detail', 'GET', '/rest/dp/dmaas/edgedc/v1/cloud-service/device-detail'),
    ('site', 'device_get_manage_object', 'GET', '/rest/neteco/phoneapp/v2/commonbusiness/device/getManageObject'),
    ('site', 'type_get_basic_motype', 'GET', '/rest/neteco/config/type/v1/get-basic-motype'),
    ('user', 'action_login', 'POST', '/action/login'),
    ('user', 'action_logout', 'POST', '/action/logout'),
    ('user', 'app_initializepassword', 'POST', '/rest/neteco/appauthen/v1/smapp/app/initializepassword'),
    ('user', 'app_token', 'DELETE', '/rest/neteco/appauthen/v1/smapp/app/token'),
    ('user', 'app_token_2', 'POST', '/rest/neteco/appauthen/v1/smapp/app/token'),
    ('user', 'app_twofactorauthentication', 'POST', '/rest/neteco/appauthen/v1/smapp/app/twofactorauthentication'),
    ('user', 'app_verifycode', 'POST', '/rest/neteco/appauthen/v1/smapp/app/verifycode'),
    ('user', 'auth_cancel_authorization', 'PUT', '/rest/dp/uidm/auth/v4/cancel-authorization'),
    ('user', 'auth_session', 'GET', '/unisess/v1/auth/session'),
    ('user', 'authenticate_checkuserpassword', 'POST', '/rest/neteco/phoneapp/v1/authenticate/v1/checkuserpassword'),
    ('user', 'authenticate_get_user_role', 'GET', '/rest/neteco/phoneapp/v1/authenticate/get-user-role'),
    ('user', 'authenticate_modifyuserpassword', 'POST', '/rest/neteco/phoneapp/v1/authenticate/v1/modifyuserpassword'),
    ('user', 'authorization_scenario', 'GET', '/rest/dpcloud/privacy/v1/authorization/{scenario}'),
    ('user', 'authorization_scenario_2', 'POST', '/rest/dpcloud/privacy/v1/authorization/{scenario}'),
    ('user', 'change_default_pwd_asp', 'POST', '/change_default_pwd.asp'),
    ('user', 'charge_register', 'POST', '/rest/neteco/appauthen/charge/register'),
    ('user', 'clauses_releases', 'GET', '/rest/dpcloud/privacy/v1/clauses/releases'),
    ('user', 'common_commoner_router_query_features', 'GET', '/rest/neteco/phoneapp/v2/common/commoner?router=query-features'),
    ('user', 'company_sendemail', 'POST', '/rest/netecophoneappservice/powermate/company/v1/sendemail'),
    ('user', 'datacenter_getuserdetailinfo', 'GET', '/rest/neteco/phoneapp/v1/datacenter/getuserdetailinfo'),
    ('user', 'datacenter_roleopers', 'GET', '/rest/neteco/phoneapp/v1/datacenter/roleopers'),
    ('user', 'get_csrf_info_asp', 'GET', '/get_csrf_info.asp'),
    ('user', 'get_modify_pwd_user_list_asp', 'POST', '/get_modify_pwd_user_list.asp'),
    ('user', 'get_user_priv_asp', 'GET', '/get_user_priv.asp'),
    ('user', 'get_verify_code_asp', 'GET', '/get_verify_code.asp'),
    ('user', 'get_verify_display_state_asp', 'GET', '/get_verify_display_state.asp'),
    ('user', 'get_verify_display_state_asp_operatetype', 'GET', '/get_verify_display_state.asp?operatetype='),
    ('user', 'get_wifi_comp_para_asp', 'POST', '/get_wifi_comp_para.asp'),
    ('user', 'privacy_policy_scenario', 'GET', '/rest/dpcloud/privacy/v1/privacy-policy/{scenario}'),
    ('user', 'proc_unauthorized_request_asp', 'POST', '/proc_unauthorized_request.asp'),
    ('user', 'query_secure_policy', 'GET', '/rest/netecophoneappservice/powermate/security/v1/policy'),
    ('user', 'request_user_state_asp', 'GET', '/request_user_state.asp'),
    ('user', 'request_user_state_asp_2', 'GET', '/request_user_state.asp'),
    ('user', 'reset_pwd', 'PUT', '/rest/netecophoneappservice/powermate/security/v1/value'),
    ('user', 'security_picture_verify_code', 'GET', '/rest/netecophoneappservice/powermate/security/v1/pictureVerifyCode'),
    ('user', 'security_usercontact', 'POST', '/rest/netecophoneappservice/powermate/security/v1/usercontact'),
    ('user', 'security_verification_code', 'POST', '/rest/netecophoneappservice/powermate/security/v1/verification_code'),
    ('user', 'set_default_users_pwd_asp', 'POST', '/set_default_users_pwd.asp'),
    ('user', 'set_recert_asp', 'GET', '/set_recert.asp'),
    ('user', 'set_recert_asp_2', 'POST', '/set_recert.asp'),
    ('user', 'set_user_info_asp', 'POST', '/set_user_info.asp'),
    ('user', 'set_wifi_comp_para_asp', 'POST', '/set_wifi_comp_para.asp'),
    ('user', 'userext_company_lookup', 'GET', '/rest/neteco/phoneapp/powermate/organization/v2/userext/company-lookup'),
    ('user', 'valid_image_code', 'POST', '/rest/netecophoneappservice/powermate/security/v1/prevalidverifycode'),
    ('user', 'vercode_path', 'GET', '/images/vercode/{path}'),
]
