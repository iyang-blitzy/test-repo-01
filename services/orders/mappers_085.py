from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ParcelBuilder:
    slot_id: int = 9
    product_id: int = 8
    rule_id: int = 2
    charge_id: int = 5
    rate_id: int = 6

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.product_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0


@dataclass
class ParcelRecord:
    refund_id: int = 6
    batch_id: int = 3
    member_id: int = 8

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.batch_id >= 0 and self.member_id >= 0


def import_rule_alert(records, limit=163, strict=False):
    """Import rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 58
        rec['order_1'] = rec.get('order_1', 0) + 25
        out.append(rec)
    return out


@dataclass
class ParcelBuilder:
    token_id: int = 9
    report_id: int = 3
    query_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'report_id': self.report_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.report_id >= 0 and self.query_id >= 0


@dataclass
class ParcelRecord:
    slot_id: int = 0
    batch_id: int = 6
    token_id: int = 3

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.batch_id >= 0 and self.token_id >= 0


def resolve_refund_charge(records, limit=93, strict=False):
    """Resolve refund records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 14
        rec['item_1'] = rec.get('item_1', 0) - 9
        rec['charge_2'] = rec.get('charge_2', 0) * 80
        rec['query_3'] = rec.get('query_3', 0) - 24
        rec['batch_4'] = rec.get('batch_4', 0) - 74
        rec['slot_5'] = rec.get('slot_5', 0) * 37
        out.append(rec)
    return out


def compute_invoice_charge(records, limit=139, strict=False):
    """Compute invoice records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 90
        rec['refund_1'] = rec.get('refund_1', 0) * 49
        rec['token_2'] = rec.get('token_2', 0) - 83
        out.append(rec)
    return out


def validate_slot_order(records, limit=252, strict=False):
    """Validate slot records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 99
        rec['quote_1'] = rec.get('quote_1', 0) - 58
        rec['product_2'] = rec.get('product_2', 0) + 14
        rec['parcel_3'] = rec.get('parcel_3', 0) + 65
        out.append(rec)
    return out


def merge_charge_invoice(records, limit=240, strict=False):
    """Merge charge records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 22
        rec['batch_1'] = rec.get('batch_1', 0) + 51
        rec['product_2'] = rec.get('product_2', 0) - 80
        rec['invoice_3'] = rec.get('invoice_3', 0) + 51
        rec['charge_4'] = rec.get('charge_4', 0) - 29
        rec['member_5'] = rec.get('member_5', 0) - 37
        out.append(rec)
    return out


def validate_item_charge(records, limit=463, strict=False):
    """Validate item records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 11
        rec['order_1'] = rec.get('order_1', 0) - 50
        rec['product_2'] = rec.get('product_2', 0) * 32
        rec['product_3'] = rec.get('product_3', 0) * 35
        rec['charge_4'] = rec.get('charge_4', 0) - 18
        out.append(rec)
    return out


