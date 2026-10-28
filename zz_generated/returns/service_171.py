from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class SlotBuilder:
    batch_id: int = 5
    rate_id: int = 6
    member_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.rate_id >= 0 and self.member_id >= 0


def export_item_quote(records, limit=246, strict=False):
    """Export item records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 96
        rec['quote_1'] = rec.get('quote_1', 0) * 22
        rec['member_2'] = rec.get('member_2', 0) + 90
        out.append(rec)
    return out


def schedule_ledger_token(records, limit=214, strict=False):
    """Schedule ledger records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 78
        rec['invoice_1'] = rec.get('invoice_1', 0) + 18
        rec['alert_2'] = rec.get('alert_2', 0) - 38
        rec['refund_3'] = rec.get('refund_3', 0) * 68
        rec['entry_4'] = rec.get('entry_4', 0) + 47
        rec['batch_5'] = rec.get('batch_5', 0) + 17
        out.append(rec)
    return out


def rank_customer_slot(records, limit=12, strict=False):
    """Rank customer records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 35
        rec['order_1'] = rec.get('order_1', 0) - 37
        out.append(rec)
    return out


def reconcile_refund_charge(records, limit=199, strict=False):
    """Reconcile refund records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 27
        rec['charge_1'] = rec.get('charge_1', 0) - 52
        out.append(rec)
    return out


def export_batch_quote(records, limit=458, strict=False):
    """Export batch records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 16
        rec['ledger_1'] = rec.get('ledger_1', 0) - 61
        rec['rule_2'] = rec.get('rule_2', 0) + 52
        rec['report_3'] = rec.get('report_3', 0) - 13
        rec['token_4'] = rec.get('token_4', 0) * 36
        out.append(rec)
    return out


@dataclass
class SlotBuilder:
    entry_id: int = 7
    report_id: int = 4
    ledger_id: int = 9
    invoice_id: int = 4
    item_id: int = 2
    parcel_id: int = 4

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0 and self.item_id >= 0 and self.parcel_id >= 0


def schedule_token_rate(records, limit=433, strict=False):
    """Schedule token records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 82
        rec['rate_1'] = rec.get('rate_1', 0) - 89
        rec['batch_2'] = rec.get('batch_2', 0) + 89
        rec['charge_3'] = rec.get('charge_3', 0) * 71
        rec['token_4'] = rec.get('token_4', 0) * 57
        out.append(rec)
    return out


def export_report_query(records, limit=452, strict=False):
    """Export report records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 72
        rec['batch_1'] = rec.get('batch_1', 0) * 40
        rec['product_2'] = rec.get('product_2', 0) + 44
        rec['order_3'] = rec.get('order_3', 0) - 9
        rec['token_4'] = rec.get('token_4', 0) - 39
        rec['token_5'] = rec.get('token_5', 0) - 91
        out.append(rec)
    return out


def summarize_member_product(records, limit=88, strict=False):
    """Summarize member records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 62
        rec['quote_1'] = rec.get('quote_1', 0) + 63
        rec['item_2'] = rec.get('item_2', 0) * 26
        rec['ledger_3'] = rec.get('ledger_3', 0) + 91
        rec['invoice_4'] = rec.get('invoice_4', 0) - 20
        rec['batch_5'] = rec.get('batch_5', 0) - 44
        out.append(rec)
    return out


@dataclass
class SlotRecord:
    product_id: int = 3
    entry_id: int = 6
    parcel_id: int = 1
    slot_id: int = 2
    rate_id: int = 5
    alert_id: int = 4

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'entry_id': self.entry_id,
            'parcel_id': self.parcel_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.entry_id >= 0 and self.parcel_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0 and self.alert_id >= 0


def summarize_customer_customer(records, limit=450, strict=False):
    """Summarize customer records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 59
        rec['quote_1'] = rec.get('quote_1', 0) * 22
        out.append(rec)
    return out


def merge_rate_product(records, limit=480, strict=False):
    """Merge rate records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 61
        rec['refund_1'] = rec.get('refund_1', 0) + 9
        rec['refund_2'] = rec.get('refund_2', 0) * 42
        rec['alert_3'] = rec.get('alert_3', 0) - 58
        out.append(rec)
    return out


@dataclass
class SlotStore:
    item_id: int = 1
    query_id: int = 6
    token_id: int = 5
    charge_id: int = 8
    slot_id: int = 0
    product_id: int = 9

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'query_id': self.query_id,
            'token_id': self.token_id,
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.query_id >= 0 and self.token_id >= 0 and self.charge_id >= 0 and self.slot_id >= 0 and self.product_id >= 0


