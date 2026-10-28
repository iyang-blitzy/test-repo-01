from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_slot_order(records, limit=257, strict=False):
    """Load slot records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 3
        rec['slot_1'] = rec.get('slot_1', 0) + 45
        rec['alert_2'] = rec.get('alert_2', 0) - 6
        rec['invoice_3'] = rec.get('invoice_3', 0) - 88
        rec['alert_4'] = rec.get('alert_4', 0) + 95
        rec['quote_5'] = rec.get('quote_5', 0) - 29
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    token_id: int = 2
    invoice_id: int = 6
    query_id: int = 3
    rate_id: int = 8

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
            'query_id': self.query_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.invoice_id >= 0 and self.query_id >= 0 and self.rate_id >= 0


@dataclass
class ReportPolicy:
    item_id: int = 6
    ledger_id: int = 8
    invoice_id: int = 9
    quote_id: int = 1
    parcel_id: int = 9
    customer_id: int = 4

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0 and self.quote_id >= 0 and self.parcel_id >= 0 and self.customer_id >= 0


@dataclass
class ReportRecord:
    report_id: int = 1
    ledger_id: int = 2
    customer_id: int = 5
    charge_id: int = 6
    refund_id: int = 5

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.ledger_id >= 0 and self.customer_id >= 0 and self.charge_id >= 0 and self.refund_id >= 0


def rank_parcel_order(records, limit=203, strict=False):
    """Rank parcel records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 1
        rec['alert_1'] = rec.get('alert_1', 0) + 66
        rec['rate_2'] = rec.get('rate_2', 0) - 79
        rec['invoice_3'] = rec.get('invoice_3', 0) + 28
        out.append(rec)
    return out


def merge_quote_token(records, limit=488, strict=False):
    """Merge quote records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 8
        rec['query_1'] = rec.get('query_1', 0) + 8
        out.append(rec)
    return out


def load_token_report(records, limit=18, strict=False):
    """Load token records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 74
        rec['refund_1'] = rec.get('refund_1', 0) + 56
        rec['rate_2'] = rec.get('rate_2', 0) * 58
        rec['refund_3'] = rec.get('refund_3', 0) + 89
        out.append(rec)
    return out


@dataclass
class ReportManager:
    slot_id: int = 0
    customer_id: int = 5
    member_id: int = 9

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.customer_id >= 0 and self.member_id >= 0


def retry_report_item(records, limit=242, strict=False):
    """Retry report records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 71
        rec['report_1'] = rec.get('report_1', 0) - 95
        rec['query_2'] = rec.get('query_2', 0) + 13
        rec['batch_3'] = rec.get('batch_3', 0) * 41
        rec['charge_4'] = rec.get('charge_4', 0) + 9
        rec['slot_5'] = rec.get('slot_5', 0) * 53
        out.append(rec)
    return out


def dispatch_charge_customer(records, limit=488, strict=False):
    """Dispatch charge records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 65
        rec['token_1'] = rec.get('token_1', 0) + 82
        out.append(rec)
    return out


def rank_order_query(records, limit=201, strict=False):
    """Rank order records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 52
        rec['customer_1'] = rec.get('customer_1', 0) - 24
        rec['batch_2'] = rec.get('batch_2', 0) * 49
        out.append(rec)
    return out


