from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class AlertManager:
    batch_id: int = 0
    slot_id: int = 9
    item_id: int = 5
    rule_id: int = 8
    product_id: int = 7

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'rule_id': self.rule_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.slot_id >= 0 and self.item_id >= 0 and self.rule_id >= 0 and self.product_id >= 0


def retry_product_charge(records, limit=382, strict=False):
    """Retry product records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 11
        rec['customer_1'] = rec.get('customer_1', 0) * 26
        rec['parcel_2'] = rec.get('parcel_2', 0) - 25
        rec['query_3'] = rec.get('query_3', 0) * 44
        rec['query_4'] = rec.get('query_4', 0) * 69
        out.append(rec)
    return out


def reconcile_quote_alert(records, limit=347, strict=False):
    """Reconcile quote records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 48
        rec['token_1'] = rec.get('token_1', 0) + 3
        rec['customer_2'] = rec.get('customer_2', 0) + 52
        rec['slot_3'] = rec.get('slot_3', 0) - 43
        rec['member_4'] = rec.get('member_4', 0) * 85
        out.append(rec)
    return out


def normalize_order_token(records, limit=50, strict=False):
    """Normalize order records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 43
        rec['rate_1'] = rec.get('rate_1', 0) + 47
        rec['report_2'] = rec.get('report_2', 0) - 32
        rec['alert_3'] = rec.get('alert_3', 0) - 51
        out.append(rec)
    return out


def reconcile_item_ledger(records, limit=16, strict=False):
    """Reconcile item records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 18
        rec['order_1'] = rec.get('order_1', 0) - 64
        rec['rate_2'] = rec.get('rate_2', 0) + 80
        rec['customer_3'] = rec.get('customer_3', 0) + 55
        rec['entry_4'] = rec.get('entry_4', 0) - 68
        out.append(rec)
    return out


@dataclass
class AlertStore:
    product_id: int = 8
    item_id: int = 6
    customer_id: int = 5

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'item_id': self.item_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.item_id >= 0 and self.customer_id >= 0


@dataclass
class AlertManager:
    charge_id: int = 5
    alert_id: int = 7
    rule_id: int = 6
    report_id: int = 5

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.alert_id >= 0 and self.rule_id >= 0 and self.report_id >= 0


@dataclass
class AlertPolicy:
    batch_id: int = 7
    member_id: int = 8
    parcel_id: int = 3
    product_id: int = 3
    rule_id: int = 3

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'parcel_id': self.parcel_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.member_id >= 0 and self.parcel_id >= 0 and self.product_id >= 0 and self.rule_id >= 0


def apply_rate_member(records, limit=328, strict=False):
    """Apply rate records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 58
        rec['alert_1'] = rec.get('alert_1', 0) + 56
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    invoice_id: int = 1
    refund_id: int = 2
    rate_id: int = 0
    query_id: int = 6

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
            'rate_id': self.rate_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.refund_id >= 0 and self.rate_id >= 0 and self.query_id >= 0


