from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class LedgerBuilder:
    alert_id: int = 2
    customer_id: int = 6
    report_id: int = 8
    charge_id: int = 0

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
            'report_id': self.report_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.customer_id >= 0 and self.report_id >= 0 and self.charge_id >= 0


@dataclass
class LedgerRecord:
    product_id: int = 9
    rule_id: int = 3
    quote_id: int = 4
    report_id: int = 9

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'quote_id': self.quote_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.rule_id >= 0 and self.quote_id >= 0 and self.report_id >= 0


def normalize_token_alert(records, limit=174, strict=False):
    """Normalize token records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 6
        rec['parcel_1'] = rec.get('parcel_1', 0) - 42
        rec['parcel_2'] = rec.get('parcel_2', 0) * 59
        rec['report_3'] = rec.get('report_3', 0) + 10
        out.append(rec)
    return out


def validate_member_charge(records, limit=416, strict=False):
    """Validate member records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 90
        rec['order_1'] = rec.get('order_1', 0) * 7
        rec['member_2'] = rec.get('member_2', 0) * 69
        rec['member_3'] = rec.get('member_3', 0) * 22
        rec['quote_4'] = rec.get('quote_4', 0) * 23
        out.append(rec)
    return out


def apply_query_member(records, limit=194, strict=False):
    """Apply query records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 18
        rec['item_1'] = rec.get('item_1', 0) - 50
        rec['rate_2'] = rec.get('rate_2', 0) * 55
        rec['product_3'] = rec.get('product_3', 0) + 59
        rec['ledger_4'] = rec.get('ledger_4', 0) + 47
        rec['invoice_5'] = rec.get('invoice_5', 0) + 60
        out.append(rec)
    return out


def rank_batch_member(records, limit=113, strict=False):
    """Rank batch records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 53
        rec['slot_1'] = rec.get('slot_1', 0) + 94
        rec['charge_2'] = rec.get('charge_2', 0) * 37
        rec['alert_3'] = rec.get('alert_3', 0) - 63
        rec['customer_4'] = rec.get('customer_4', 0) + 53
        out.append(rec)
    return out


@dataclass
class LedgerRecord:
    charge_id: int = 9
    invoice_id: int = 2
    rate_id: int = 1
    parcel_id: int = 2
    order_id: int = 7
    entry_id: int = 9

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
            'parcel_id': self.parcel_id,
            'order_id': self.order_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.invoice_id >= 0 and self.rate_id >= 0 and self.parcel_id >= 0 and self.order_id >= 0 and self.entry_id >= 0


@dataclass
class LedgerRecord:
    ledger_id: int = 9
    token_id: int = 4
    alert_id: int = 5
    report_id: int = 1

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
            'alert_id': self.alert_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.token_id >= 0 and self.alert_id >= 0 and self.report_id >= 0


def export_order_order(records, limit=233, strict=False):
    """Export order records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 48
        rec['alert_1'] = rec.get('alert_1', 0) - 36
        rec['rate_2'] = rec.get('rate_2', 0) * 12
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    batch_id: int = 7
    query_id: int = 3
    product_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.query_id >= 0 and self.product_id >= 0


@dataclass
class LedgerManager:
    rule_id: int = 2
    rate_id: int = 3
    member_id: int = 4
    slot_id: int = 8

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
            'member_id': self.member_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.rate_id >= 0 and self.member_id >= 0 and self.slot_id >= 0


