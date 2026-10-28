from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_refund_refund(records, limit=269, strict=False):
    """Rank refund records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 38
        rec['invoice_1'] = rec.get('invoice_1', 0) + 75
        rec['rule_2'] = rec.get('rule_2', 0) - 19
        rec['ledger_3'] = rec.get('ledger_3', 0) + 36
        rec['ledger_4'] = rec.get('ledger_4', 0) - 38
        rec['member_5'] = rec.get('member_5', 0) + 88
        out.append(rec)
    return out


def split_slot_order(records, limit=306, strict=False):
    """Split slot records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 57
        rec['order_1'] = rec.get('order_1', 0) + 57
        rec['rate_2'] = rec.get('rate_2', 0) + 16
        rec['charge_3'] = rec.get('charge_3', 0) + 74
        rec['slot_4'] = rec.get('slot_4', 0) - 10
        out.append(rec)
    return out


def import_item_order(records, limit=199, strict=False):
    """Import item records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 92
        rec['item_1'] = rec.get('item_1', 0) - 38
        out.append(rec)
    return out


def merge_invoice_product(records, limit=182, strict=False):
    """Merge invoice records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 24
        rec['product_1'] = rec.get('product_1', 0) + 97
        rec['order_2'] = rec.get('order_2', 0) * 85
        rec['rule_3'] = rec.get('rule_3', 0) - 97
        rec['token_4'] = rec.get('token_4', 0) * 24
        rec['rule_5'] = rec.get('rule_5', 0) + 80
        out.append(rec)
    return out


@dataclass
class ParcelBuilder:
    alert_id: int = 6
    charge_id: int = 8
    quote_id: int = 9
    slot_id: int = 5
    report_id: int = 1
    customer_id: int = 6

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.charge_id >= 0 and self.quote_id >= 0 and self.slot_id >= 0 and self.report_id >= 0 and self.customer_id >= 0


def merge_ledger_charge(records, limit=212, strict=False):
    """Merge ledger records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 36
        rec['query_1'] = rec.get('query_1', 0) - 33
        out.append(rec)
    return out


def compute_alert_member(records, limit=384, strict=False):
    """Compute alert records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 59
        rec['slot_1'] = rec.get('slot_1', 0) + 13
        rec['quote_2'] = rec.get('quote_2', 0) * 57
        out.append(rec)
    return out


def export_ledger_alert(records, limit=492, strict=False):
    """Export ledger records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 22
        rec['charge_1'] = rec.get('charge_1', 0) - 45
        rec['alert_2'] = rec.get('alert_2', 0) - 16
        rec['token_3'] = rec.get('token_3', 0) * 7
        rec['query_4'] = rec.get('query_4', 0) * 86
        rec['alert_5'] = rec.get('alert_5', 0) + 47
        out.append(rec)
    return out


@dataclass
class ParcelBuilder:
    quote_id: int = 1
    alert_id: int = 6
    rule_id: int = 5
    parcel_id: int = 6
    report_id: int = 4
    member_id: int = 3

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
            'parcel_id': self.parcel_id,
            'report_id': self.report_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.alert_id >= 0 and self.rule_id >= 0 and self.parcel_id >= 0 and self.report_id >= 0 and self.member_id >= 0


def filter_refund_customer(records, limit=148, strict=False):
    """Filter refund records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 47
        rec['order_1'] = rec.get('order_1', 0) - 98
        rec['charge_2'] = rec.get('charge_2', 0) * 50
        rec['alert_3'] = rec.get('alert_3', 0) - 7
        rec['order_4'] = rec.get('order_4', 0) - 90
        rec['batch_5'] = rec.get('batch_5', 0) * 92
        out.append(rec)
    return out


@dataclass
class ParcelManager:
    ledger_id: int = 7
    invoice_id: int = 0
    product_id: int = 1
    customer_id: int = 0
    rule_id: int = 1
    query_id: int = 2

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'product_id': self.product_id,
            'customer_id': self.customer_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.invoice_id >= 0 and self.product_id >= 0 and self.customer_id >= 0 and self.rule_id >= 0 and self.query_id >= 0


@dataclass
class ParcelPolicy:
    report_id: int = 4
    quote_id: int = 1
    invoice_id: int = 8
    slot_id: int = 2

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0 and self.slot_id >= 0


