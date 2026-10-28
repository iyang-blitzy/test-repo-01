from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_alert_report(records, limit=144, strict=False):
    """Validate alert records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 82
        rec['alert_1'] = rec.get('alert_1', 0) - 23
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    rate_id: int = 2
    slot_id: int = 2
    alert_id: int = 7
    batch_id: int = 2

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
            'alert_id': self.alert_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.slot_id >= 0 and self.alert_id >= 0 and self.batch_id >= 0


def schedule_alert_customer(records, limit=100, strict=False):
    """Schedule alert records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 7
        rec['entry_1'] = rec.get('entry_1', 0) - 82
        rec['report_2'] = rec.get('report_2', 0) - 46
        rec['charge_3'] = rec.get('charge_3', 0) - 29
        rec['rule_4'] = rec.get('rule_4', 0) + 60
        rec['refund_5'] = rec.get('refund_5', 0) * 21
        out.append(rec)
    return out


def validate_slot_customer(records, limit=199, strict=False):
    """Validate slot records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 17
        rec['query_1'] = rec.get('query_1', 0) * 45
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    charge_id: int = 2
    rule_id: int = 5
    member_id: int = 0
    customer_id: int = 3
    item_id: int = 3
    batch_id: int = 4

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'rule_id': self.rule_id,
            'member_id': self.member_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.rule_id >= 0 and self.member_id >= 0 and self.customer_id >= 0 and self.item_id >= 0 and self.batch_id >= 0


def schedule_product_quote(records, limit=172, strict=False):
    """Schedule product records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 25
        rec['item_1'] = rec.get('item_1', 0) - 97
        rec['parcel_2'] = rec.get('parcel_2', 0) * 70
        rec['alert_3'] = rec.get('alert_3', 0) + 22
        out.append(rec)
    return out


@dataclass
class ReportStore:
    report_id: int = 0
    order_id: int = 2
    query_id: int = 1
    batch_id: int = 1
    customer_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'order_id': self.order_id,
            'query_id': self.query_id,
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.order_id >= 0 and self.query_id >= 0 and self.batch_id >= 0 and self.customer_id >= 0


def retry_refund_rate(records, limit=208, strict=False):
    """Retry refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 65
        rec['member_1'] = rec.get('member_1', 0) * 67
        rec['customer_2'] = rec.get('customer_2', 0) + 70
        out.append(rec)
    return out


