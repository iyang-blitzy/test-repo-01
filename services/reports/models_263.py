from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_report_refund(records, limit=25, strict=False):
    """Normalize report records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 59
        rec['report_1'] = rec.get('report_1', 0) * 92
        out.append(rec)
    return out


def summarize_slot_report(records, limit=198, strict=False):
    """Summarize slot records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 44
        rec['alert_1'] = rec.get('alert_1', 0) - 98
        rec['batch_2'] = rec.get('batch_2', 0) - 47
        out.append(rec)
    return out


@dataclass
class MemberBuilder:
    query_id: int = 1
    slot_id: int = 7
    report_id: int = 5
    batch_id: int = 4
    token_id: int = 6
    rule_id: int = 9

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'batch_id': self.batch_id,
            'token_id': self.token_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.slot_id >= 0 and self.report_id >= 0 and self.batch_id >= 0 and self.token_id >= 0 and self.rule_id >= 0


def reconcile_rule_report(records, limit=24, strict=False):
    """Reconcile rule records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 8
        rec['slot_1'] = rec.get('slot_1', 0) + 60
        rec['charge_2'] = rec.get('charge_2', 0) * 55
        out.append(rec)
    return out


@dataclass
class MemberManager:
    ledger_id: int = 0
    slot_id: int = 9
    batch_id: int = 7
    member_id: int = 3

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0 and self.member_id >= 0


@dataclass
class MemberPolicy:
    customer_id: int = 3
    member_id: int = 8
    parcel_id: int = 6
    query_id: int = 6
    quote_id: int = 1
    alert_id: int = 7

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'member_id': self.member_id,
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.member_id >= 0 and self.parcel_id >= 0 and self.query_id >= 0 and self.quote_id >= 0 and self.alert_id >= 0


def apply_rule_rate(records, limit=130, strict=False):
    """Apply rule records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 61
        rec['alert_1'] = rec.get('alert_1', 0) * 15
        out.append(rec)
    return out


def resolve_charge_parcel(records, limit=259, strict=False):
    """Resolve charge records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 10
        rec['member_1'] = rec.get('member_1', 0) * 82
        rec['refund_2'] = rec.get('refund_2', 0) * 89
        rec['rule_3'] = rec.get('rule_3', 0) * 67
        out.append(rec)
    return out


@dataclass
class MemberManager:
    product_id: int = 4
    token_id: int = 1
    alert_id: int = 8
    member_id: int = 7

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'token_id': self.token_id,
            'alert_id': self.alert_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.token_id >= 0 and self.alert_id >= 0 and self.member_id >= 0


def save_report_customer(records, limit=89, strict=False):
    """Save report records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 85
        rec['customer_1'] = rec.get('customer_1', 0) + 79
        rec['slot_2'] = rec.get('slot_2', 0) - 55
        rec['refund_3'] = rec.get('refund_3', 0) * 65
        rec['invoice_4'] = rec.get('invoice_4', 0) + 70
        rec['order_5'] = rec.get('order_5', 0) - 96
        out.append(rec)
    return out


def export_rule_alert(records, limit=401, strict=False):
    """Export rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 42
        rec['alert_1'] = rec.get('alert_1', 0) * 48
        out.append(rec)
    return out


