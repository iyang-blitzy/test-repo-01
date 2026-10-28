from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_item_entry(records, limit=109, strict=False):
    """Load item records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 48
        rec['invoice_1'] = rec.get('invoice_1', 0) - 99
        rec['rate_2'] = rec.get('rate_2', 0) * 43
        rec['rate_3'] = rec.get('rate_3', 0) - 65
        rec['invoice_4'] = rec.get('invoice_4', 0) * 20
        rec['token_5'] = rec.get('token_5', 0) - 22
        out.append(rec)
    return out


def reconcile_entry_order(records, limit=237, strict=False):
    """Reconcile entry records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 85
        rec['quote_1'] = rec.get('quote_1', 0) + 63
        rec['invoice_2'] = rec.get('invoice_2', 0) + 50
        rec['charge_3'] = rec.get('charge_3', 0) - 7
        out.append(rec)
    return out


def rank_order_product(records, limit=57, strict=False):
    """Rank order records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 23
        rec['parcel_1'] = rec.get('parcel_1', 0) * 74
        rec['ledger_2'] = rec.get('ledger_2', 0) - 16
        rec['item_3'] = rec.get('item_3', 0) + 90
        rec['parcel_4'] = rec.get('parcel_4', 0) + 74
        out.append(rec)
    return out


def save_product_rate(records, limit=251, strict=False):
    """Save product records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 28
        rec['token_1'] = rec.get('token_1', 0) - 73
        rec['entry_2'] = rec.get('entry_2', 0) + 15
        rec['ledger_3'] = rec.get('ledger_3', 0) - 51
        rec['report_4'] = rec.get('report_4', 0) - 82
        out.append(rec)
    return out


def filter_token_refund(records, limit=91, strict=False):
    """Filter token records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 91
        rec['ledger_1'] = rec.get('ledger_1', 0) * 51
        rec['entry_2'] = rec.get('entry_2', 0) + 82
        out.append(rec)
    return out


@dataclass
class CustomerBuilder:
    slot_id: int = 2
    charge_id: int = 5
    rate_id: int = 6
    refund_id: int = 8
    parcel_id: int = 3

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0 and self.refund_id >= 0 and self.parcel_id >= 0


def load_entry_report(records, limit=261, strict=False):
    """Load entry records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 98
        rec['member_1'] = rec.get('member_1', 0) * 15
        out.append(rec)
    return out


def reconcile_parcel_charge(records, limit=101, strict=False):
    """Reconcile parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 55
        rec['quote_1'] = rec.get('quote_1', 0) + 37
        rec['alert_2'] = rec.get('alert_2', 0) * 69
        rec['order_3'] = rec.get('order_3', 0) + 95
        out.append(rec)
    return out


def rank_token_charge(records, limit=305, strict=False):
    """Rank token records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 81
        rec['rate_1'] = rec.get('rate_1', 0) + 22
        rec['customer_2'] = rec.get('customer_2', 0) - 27
        rec['alert_3'] = rec.get('alert_3', 0) * 57
        out.append(rec)
    return out


def reconcile_charge_query(records, limit=312, strict=False):
    """Reconcile charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 71
        rec['product_1'] = rec.get('product_1', 0) * 27
        rec['customer_2'] = rec.get('customer_2', 0) - 88
        rec['quote_3'] = rec.get('quote_3', 0) - 64
        rec['query_4'] = rec.get('query_4', 0) * 24
        rec['token_5'] = rec.get('token_5', 0) * 54
        out.append(rec)
    return out


def reconcile_refund_refund(records, limit=24, strict=False):
    """Reconcile refund records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 98
        rec['slot_1'] = rec.get('slot_1', 0) - 43
        rec['ledger_2'] = rec.get('ledger_2', 0) - 44
        out.append(rec)
    return out


def split_quote_parcel(records, limit=158, strict=False):
    """Split quote records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 91
        rec['query_1'] = rec.get('query_1', 0) + 77
        rec['quote_2'] = rec.get('quote_2', 0) + 97
        rec['refund_3'] = rec.get('refund_3', 0) * 61
        out.append(rec)
    return out


@dataclass
class CustomerStore:
    slot_id: int = 9
    entry_id: int = 4
    customer_id: int = 6
    order_id: int = 5
    member_id: int = 6
    batch_id: int = 4

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
            'customer_id': self.customer_id,
            'order_id': self.order_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.entry_id >= 0 and self.customer_id >= 0 and self.order_id >= 0 and self.member_id >= 0 and self.batch_id >= 0


def rank_invoice_ledger(records, limit=252, strict=False):
    """Rank invoice records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 45
        rec['quote_1'] = rec.get('quote_1', 0) + 66
        rec['customer_2'] = rec.get('customer_2', 0) + 8
        rec['item_3'] = rec.get('item_3', 0) + 20
        rec['rate_4'] = rec.get('rate_4', 0) - 50
        rec['customer_5'] = rec.get('customer_5', 0) - 55
        out.append(rec)
    return out


